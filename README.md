Emergency Document Organizer
----------------------------------------------------------------------------------------------------
📌 Project Overview

Emergency Document Organizer is a document management and reminder system developed to help users securely manage important personal documents and avoid missing renewal deadlines. The application allows users to store document details such as the document name, issue date, expiry date, and reminder preference. Based on the reminder period selected by the user (e.g., 10 days before expiry), the system automatically sends a reminder notification before the document expires.

This project addresses a common real-world problem by helping users renew important documents such as Aadhaar Card, Passport, Driving License, PAN Card, Insurance, and other certificates on time.

Features
-----------------------------------------------------------------------------------------------------
User Registration and Login
Add, Update, Delete, and View Documents
Store Issue Date and Expiry Date
Custom Reminder Settings (e.g., 5, 10, 15, or 30 days before expiry)
Automatic Reminder Before Document Expiry
Secure Storage of Document Information
REST API-based Backend using FastAPI
SQL Database Integration

Tech Stack
------------------------------------------------------------------------------------------------------
Backend
Python
FastAPI

Database
SQL (SQLite/MySQL)

Version Control
Git
GitHub

How It Works
-------------------------------------------------------------------------------------------------------
User logs into the application.
Adds document details:
Document Name
Document Number
Issue Date
Expiry Date
Reminder Days
The information is stored in the SQL database.
The system continuously checks document expiry dates.
If the reminder condition is met (for example, 10 days before expiry), the user receives a reminder notification.
The user renews the document before it expires.

Real-World Use Cases
------------------------------------------------------------------------------------------------------
Aadhaar Card ,PAN Card ,Passport ,Driving License ,Vehicle Insurance ,Health Insurance ,Educational Certificates ,Employee ID Renewal ,Visa Documents ,

Key Features Implemented
--------------------------------------------------------------------------------------------------------
CRUD Operations ,RESTful API Development ,SQL Database Integration , Reminder Scheduling Logic , Input Validation ,Error Handling
