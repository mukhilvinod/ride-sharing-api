# Ride Sharing API

This project is a backend API for a ride-sharing system built using Django and Django REST Framework.

## Features

* User Registration
* User Login
* Create Ride Request
* View All Rides
* View Available Rides for Drivers
* Driver Accept Ride
* Update Ride Status
* Update Driver Location (Bonus Feature)

## Technologies Used

* Python
* Django
* Django REST Framework
* SQLite

## API Endpoints

### Register

POST /api/register/

### Login

POST /api/login/

### Create Ride

POST /api/addRide/

### View All Rides

GET /api/allRides/

### Available Rides

GET /api/availableRides/

### Accept Ride

PUT /api/updateRide/<ride_id>/

### Update Driver Location

PUT /api/updateLocation/<ride_id>/

## How to Run

1. Clone the repository
2. Install dependencies
3. Run migrations
4. Start server

```
python manage.py runserver
```
