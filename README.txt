SK Point Tracker Database Information

-- Member Login: --
Username: member1
Password: password1

-- Admin Login: --
Username: admin1
Password: password1

- This is how you will update the member points:
- Check off the category aligned with their username
- Then check update points for (member name)
- ONLY ONE CAN BE UPDATED AT ONCE FOR NOW

----------------------------------------------------------------------------------------------------

-- SQL Database: "SKpoints.db" --

Table 1: users (used to store the contents of specific users)
- id
- username
- password 
- role

Table 2: member_points (used to track points for the members)
- id
- username (refrenced through users)
- total_points (to update point value)

Table 3: point_cat (used to align the points with the categories checked)
- id
- username 
- category

Table 4: category_name (used to be able to have multiple users)
- id
- category

----------------------------------------------------------------------------------------------------
