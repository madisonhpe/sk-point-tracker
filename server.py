from flask import Flask, render_template, request, session, flash, redirect, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = b"\xb59[\x85\xeb\xb5\xe5'\xc9{\xb5\x98\x13\x89\xe8\xe1\xa6\xd8*\x0e\x89\x84>\xfe"
my_db = 'SKpoints.db'

@app.route("/index")
def index():
    user_id = session['user_id'] # this is for when the member is logged in, it will get their id

    with sqlite3.connect(my_db) as db: # connect to the database
        db.row_factory = sqlite3.Row # set it to be read in row format
        c = db.cursor() # set the execute cursor to be c, so we don't have to type out full word
        c.execute('SELECT username FROM users WHERE id = ?', (user_id,)) #get the username based on their user_id
        user = c.fetchone() # and then fetch their user
        c.close()

    return render_template('index.html', username=user['username']) # set username to be the user to it can be printed in html based on login

@app.route("/dashboard")
def dashboard():
    user_id = session['user_id']

    # explained before
    with sqlite3.connect(my_db) as db:
        db.row_factory = sqlite3.Row
        c = db.cursor()

        # get the users id and set it to username so i can use it instead
        c.execute('SELECT username FROM users WHERE id = ?', (user_id,))
        user = c.fetchone()
        username = user['username'] # set username to be the users so it can be reused easy

        # get the total points
        c.execute('SELECT total_points FROM member_points WHERE username = ?', (username,))
        result = c.fetchone()
        points = result['total_points'] if result else 0

        # get all of the categories
        categories = c.execute('SELECT category,checked FROM point_cat WHERE username = ?', (username,))
        cnt = 0 # set a count
        for cat in categories: #loop through the categories
            if cat['checked'] == "true": #find which one is checked
                cnt += 1 # then update the count
        categories = c.execute('SELECT category,checked FROM point_cat WHERE username = ?', (username,)) # get the checked categories for that username

    return render_template('dashboard.html', username=username, points = points, cnt = cnt, categories=categories) # render it

@app.route("/events")
def events():
    return render_template('events.html')

@app.route("/leaderboard")
def leaderboard():

    # explained before
    with sqlite3.connect(my_db) as db:
        db.row_factory = sqlite3.Row
        c = db.cursor()

        c.execute('SELECT username FROM users WHERE role != ?', ("admin",)) # get the usernames of users that are not admins
        users = c.fetchall() # fetch all the users

        leaderboard = [] # create an empty list to store the data in so we can print in html

        for user in users: # this loops through all users in the db
            username = user['username'] # sets the username to the user, just easier use

            # https://www.w3schools.com/python/python_mysql_orderby.asp -- ORDER BY source
            c.execute('SELECT total_points FROM member_points WHERE username = ?', (username,))
            points = c.fetchone() # only fetch for the specific user, not all data

            total_points = points['total_points'] # set the total points to what we fetched
            leaderboard.append({'username': username, 'total_points': total_points}) # then append to the list we have, with users & points

    
    return render_template('leaderboard.html', leaderboard=leaderboard) # then render all of the usernames to the leaderboard from db

@app.route("/admin", methods = ['GET', 'POST'])
def admin():
    with sqlite3.connect(my_db) as db:
         db.row_factory = sqlite3.Row
         c=db.cursor()

         c.execute('SELECT id,username FROM users WHERE role != ?', ('admin',)) # get the usernames that are not admins
         users = c.fetchall() # fetch all

         c.execute('SELECT id, username,category, checked from point_cat') # get all of the categories associated with the usernames and ids, to track points
         categories = c.fetchall() # fetch all categories

         c.execute('SELECT category FROM category_name') # then get all of the category names
         category_names = c.fetchall() # fetch all the category names

         if request.method == "POST": # get data back from the form in html
             checked_ids = request.form.getlist('checked') # check for all of the checked off categories
             user = request.form.get("username") # and then get the usernames of the checked off categories for that user
             print(user)
         
             for checked_id in checked_ids: # loop through all the checked categories, synced to each user
                 c.execute('UPDATE point_cat SET checked = ? WHERE username = ? AND id = ?', ("true", user, checked_id)) # update the categories that are checked to true

             all_id = [str(cat['id']) for cat in categories] #then go through all of the ids
             for category_id in all_id: # loop
                 if category_id not in checked_ids: # if the category is not checked
                     c.execute('UPDATE point_cat SET checked = ? WHERE username = ? AND id = ?', ("false", user, category_id)) # then set that category to false, so it will show unchecked

             # https://www.w3schools.com/sql/sql_count.asp -- SOURCE
             c.execute('SELECT COUNT(*) FROM point_cat WHERE username = ? AND checked = ?', (user, "true"))
             count_true = c.fetchone()[0]
        
             c.execute('SELECT COUNT(*) FROM point_cat WHERE username = ? AND checked = ?', (user, "false"))
             count_false = c.fetchone()[0]

             if checked_ids: # if the category is checked:
                 updated_points = count_true # it will create a count with how many are true (checked)
             else:
                 updated_points = 0  # if not checked, it will create a count with false (unchecked)

             c.execute('SELECT total_points FROM member_points WHERE username = ?', (user,)) # get the total points from user
             result = c.fetchone() 

             print(updated_points) # this was to debug

             # update the members total points, for which count is being applied (true or false)
             c.execute('UPDATE member_points SET total_points = ? WHERE username = ?', (updated_points, user)) 

         db.commit() # save changes
    return render_template("admin.html", users=users, categories=categories, category_names = category_names) #render it all

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST': # get the data from the form used to login
        username = request.form['username'] # get the username to the username sent in form
        password = request.form['password'] # and then get the password to the password sent
        user = None
    

        # same before
        with sqlite3.connect(my_db) as db:
            db.row_factory = sqlite3.Row
            c=db.cursor()
            c.execute('SELECT * FROM users WHERE username = ? and password = ?', (username,password)) # select from the db what is sent in through form
            user=c.fetchone() # fetch the one user that is typed in
            c.close()
            if user: # check for the data sent in through form
                session['user_id'] = user['id'] # set the user_id to just id
                session['role'] = user['role'] # and then set the role to role, same as before
                return redirect(url_for('index')) # then redirect to the index with login creds -- admins & members
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear() # clear all of th data from the session
    return redirect(url_for('login')) # then redirect to the login page

app.run(host='0.0.0.0', port=6009, debug=True)
