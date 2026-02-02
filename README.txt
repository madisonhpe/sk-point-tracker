SK POINT TRACKER DATABASE

This project is a database system to track and update points for members.
It includes member and admin roles and a menu-driven interface (or script) to manage points.

LOGIN CREDENTIALS (EXAMPLE)

Use these example accounts to test the system:

-- Member Login --
Username: member1
Password: examplepassword

-- Admin Login --
Username: admin1
Password: examplepassword

Note: For security, these passwords are examples.

USAGE NOTES

To update member points:

Select the category aligned with the member’s username.

Update points for the selected member.

Only one member can be updated at a time.

DATABASE STRUCTURE

Database file: SKpoints.db

users
Stores user credentials and roles:
- id
- username
- password
- role

member_points
Tracks total points for members:
- id
- username (references users)
- total_points

point_cat
Links members to categories:
- id
- username
- category

category_name
Stores available categories:
- id
- category

NOTES
- All tables work together to track and update member points based on categories.

- The database is pre-populated with sample data for testing.
