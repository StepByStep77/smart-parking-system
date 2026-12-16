# smart-parking-system
#Smart Parking Management System (SPMS)

A web-based platform that helps drivers find and reserve parking spots online, and helps parking operators manage their parking zones, spots and reservations.

##  Features
- Secure registration and login with role-based access (Admin, Parking Operator, Driver)
- Parking operators can create parking zones and spots, and set prices and opening hours
- Drivers can search available spots, make reservations and cancel bookings
- **Double-booking prevention:** a spot cannot be reserved twice for overlapping times
- Automatic price calculation based on hourly rate and duration
- Reservation status tracking: pending, active, completed, cancelled
- Booking history for drivers and operators

## User Roles
| Role | Permissions |
|------|-------------|
| Admin | Manage users and operators, oversee the platform |
| Parking Operator | Manage zones, spots, prices and reservations |
| Driver | Manage vehicles, search spots, reserve and cancel |

## Tech Stack
- **Frontend:** React.js + TypeScript
- **Backend:** Python, Django REST Framework
- **Database:** PostgreSQL (SQLite during development)
- **Tools:** Postman, Git & GitHub

##  Project Structure
```
smart-parking-system/
├── backend/
│   ├── accounts/      # Custom user model and authentication
│   ├── parking/       # Zones, spots, vehicles, reservations
│   ├── config/        # Django settings and URLs
│   ├── manage.py
│   └── requirements.txt
└── frontend/          # React + TypeScript app (coming soon)
```

##  Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
The backend runs at `http://127.0.0.1:8000/`.

## Project Status
- [x] Project setup and custom user model with roles
- [ ] Parking zone, spot, vehicle and reservation models
- [ ] REST API endpoints and JWT authentication
- [ ] React + TypeScript frontend
- [ ] Testing and deployment

## Future Enhancements
- IoT sensors for real-time spot occupancy detection
- Online payment integration
- Mobile application
- Analytics dashboard for operators

##  Author
**Binay Dhital**
