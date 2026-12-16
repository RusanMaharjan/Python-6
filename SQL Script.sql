/*
 * Create Table
 * ---------------
 * Create Table Table_Name (
 * 		col_name datatype constraint,
 * 		col_name datatype constraint,
 * 		col_name datatype constraint
 * );
 * 
*/

Create Table Customers (
	customer_id integer primary key autoincrement, -- auto generated key
	customer_name text not null,
	customer_phone text not null unique,
	customer_email text not null unique,
	address text not null,
	customer_type text not null check (
		customer_type in ('VIP', 'Regular', 'Non-Regular')
	)
); 


-- See all data and table structure
-- select * from table_name; -> (*) -> Everything

select address, customer_type, customer_phone, customer_name from customers;

/*
	Insert Data
	-------------
	Insert into Table_Name (col1, col2, col3) values (val1, val2, val3);
*/

Insert into Customers (customer_name, customer_phone, customer_email, address, customer_type)
values ('Arthur Morgan', '1234567890', 'aaaa@gmail.com', 'Kathmandu', 'kfdsajfklds');


-- Insert, Update, Delete -> Commit (Permanent Changes)


/*
 *  Update Data
 * ----------------
 * update table_name set col_name = value where pk_col = value;
*/

update staff set staff_phone = '3456780912' where staff_id = 2;



/*
 * Delete
 * ---------
 * 1. Delete
 * 		- delete from table_name where pk_col = value;
 * 		- It does not reset table structure.
 * 
 * 
 * 2. Truncate -- doesnot work
 *		- Truncate table table_name; 
 *		- It resets table structure.
*/






















