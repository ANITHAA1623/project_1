# #CREATE TABLE student(
# 	id serial PRIMARY KEY,
# 	name VARCHAR(100),
# 	dept VARCHAR(100),
# 	subject VARCHAR(100),
# 	marks integer
# );

# ---inserting the values:

# INSERT INTO student (name , dept, subject , marks)
# VALUES ('bhuvi' , 'aiml' , 'maths' , '78');

# ---select is used to read the database:
# select * from student

# ---update is used for the changes in the table:

# update  student
# SET marks = '90'
# where id = 1

# ---alter is used to add the new features in the table:
# alter table student 
# add column dept_no integer;

# INSERT INTO student(dept_no)
# VALUES ('4');

# ---delete is used for the delete the values from the database:
# DELETE FROM student
# where id = 2

# update student
# set dept_no = 5
# where id = 1