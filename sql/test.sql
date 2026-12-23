create database books;

CREATE TABLE Publisher (
    publisher_id INT PRIMARY KEY,
    publisher_name VARCHAR(50),
    city VARCHAR(30)
);

CREATE TABLE Book (
    book_id INT PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(50),
    category VARCHAR(30),
    price DECIMAL(10,2),
    publisher_id INT,
    FOREIGN KEY (publisher_id) REFERENCES Publisher(publisher_id)
);

CREATE TABLE Sale (
    sale_id INT PRIMARY KEY,
    book_id INT,
    quantity INT,
    sale_date DATE,
    discount DECIMAL(5,2),
    FOREIGN KEY (book_id) REFERENCES Book(book_id)
);

CREATE TABLE Doctor (
    doctor_id INT PRIMARY KEY,
    doctor_name VARCHAR(50),
    specialization VARCHAR(50),
    consultation_fee DECIMAL(10,2)
);

CREATE TABLE Patient (
    patient_id INT PRIMARY KEY,
    patient_name VARCHAR(50),
    age INT,
    blood_group VARCHAR(5),
    doctor_id INT,
    FOREIGN KEY (doctor_id) REFERENCES Doctor(doctor_id)
);

INSERT INTO Publisher VALUES
(1, 'Oxford Press', 'Pune'),
(2, 'Pearson', 'Mumbai'),
(3, 'McGraw Hill', 'Delhi'),
(4, 'Penguin', 'London'),
(5, 'HarperCollins', 'Chennai');

INSERT INTO Book VALUES
(101, 'Python Basics', 'John Smith', 'Education', 450.00, 1),
(102, 'Web Development', 'Mark Lee', 'Technology', 600.00, 2),
(103, 'Data Science', 'Anita Sharma', 'Technology', 750.00, 3),
(104, 'The Silent Patient', 'Alex Michaelides', 'Thriller', 350.00, 4),
(105, 'SQL Mastery', 'David Miller', 'Education', 500.00, 1);

INSERT INTO Sale VALUES
(201, 101, 3, '2026-10-01', 5.00),
(202, 102, 2, '2026-10-05', 10.00),
(203, 103, 4, '2026-10-10', 0.00),
(204, 104, 1, '2026-10-15', 15.00),
(205, 105, 5, '2026-10-20', 8.00);

INSERT INTO Doctor VALUES
(301, 'Dr. Amit Patil', 'Cardiology', 800.00),
(302, 'Dr. Neha Shah', 'Dermatology', 600.00),
(303, 'Dr. Raj Mehta', 'Orthopedics', 700.00),
(304, 'Dr. Priya Joshi', 'Neurology', 1000.00),
(305, 'Dr. Karan Rao', 'Pediatrics', 500.00);

INSERT INTO Patient VALUES
(401, 'Rahul', 25, 'A+', 301),
(402, 'Sneha', 32, 'B+', 302),
(403, 'Vikas', 45, 'O+', 303),
(404, 'Priya', 19, 'AB+', 304),
(405, 'Anaya', 12, 'O-', 305);


select title from book where category = "Technology";
select title from book where price > 600 and category = "Technology";


select title, category from book where category in ("Thriller", "Education");
select title, price from book where price between 200 and 800 order by price asc;

select title from book where title like "T%";


select p.* from publisher p
inner join book b
on p.publisher_id = b.publisher_id
where publisher_name like "%Hill%";


select upper(title), lower(author) from book;
select title from book;
select trim(title) from book;

select substr(author, 1, 3) from book;

select category, avg(price) as avg
from book
group by category
having avg(price)>600;