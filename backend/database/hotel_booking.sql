CREATE DATABASE hotel_booking;

USE hotel_booking;

CREATE TABLE bookings(
    id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(100),
    hotel_name VARCHAR(100),
    booking_date DATE
);