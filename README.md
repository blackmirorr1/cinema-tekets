# Cinema Tickets API

A complete Cinema Reservation REST API built using Django REST Framework with authentication, permissions, pagination, and multiple DRF architectures including FBV, CBV, Mixins, Generics, and ViewSets.

---

## Features

- Movie Management
- Guest Management
- Reservation System
- Token Authentication
- Custom Permissions
- Pagination
- Search Movies API
- CRUD Operations using DRF

---

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite

---

## API Concepts Used

This project demonstrates multiple DRF approaches:

- Function Based Views (FBV)
- Class Based Views (CBV)
- Mixins
- Generic Views
- ViewSets
- Authentication
- Permissions
- Signals

---

## Models

### Movie
Stores movie information:
- movie_name
- description
- hall
- date
- time

### Guest
Stores guest information:
- name
- mobile
- email

### Reservation
Connects guests with movies.

### Post
Simple authenticated post model.

---

## Main Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/guests/` | Get all guests |
| POST | `/guests/` | Create guest |
| GET | `/Movies/` | Get all movies |
| POST | `/Movies/` | Create movie |
| GET | `/reservation/` | Get reservations |
| POST | `/reservation/` | Create reservation |
| POST | `/api-token-auth` | Get auth token |

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/cinema-tickets-api.git
cd cinema-tickets-api
