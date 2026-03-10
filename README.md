# Smart Job Tracker

Smart Job Tracker is a web application that helps users manage and track job applications in an organized way.
The system allows users to add, view, update, and delete job applications while monitoring interview progress.

This project demonstrates full-stack web development along with containerization and orchestration using Docker and Kubernetes.

---

## Features

* User login authentication
* Dashboard with application statistics
* Add new job applications
* View all applications
* Edit application details
* Delete applications
* Status tracking (Applied, Interview, Offer, Rejected)
* Search and filter applications
* Dark mode UI
* Modern dashboard interface
* Docker containerization
* Kubernetes deployment

---

## Tech Stack

**Frontend**

* HTML
* CSS
* JavaScript

**Backend**

* Python
* Flask

**Database**

* SQLite

**DevOps**

* Docker
* Docker Hub
* Kubernetes

---

## Project Structure

```
job-tracker
│
├── app.py
├── database.db
├── Dockerfile
├── requirements.txt
├── deployment.yaml
├── service.yaml
├── .dockerignore
│
├── templates
│   ├── base.html
│   ├── dashboard.html
│   ├── applications.html
│   ├── add_application.html
│   ├── login.html
│
└── static
    ├── styles.css
    └── bg.jpg
```

---

## How the System Works

1. User logs into the system
2. Dashboard shows total job applications and statistics
3. User can add a new job application
4. Applications are stored in the SQLite database
5. Users can view, update, search, or delete applications
6. Status updates help track job progress

---

## Running the Project Locally

Install dependencies

```
pip install -r requirements.txt
```

Run the application

```
python app.py
```

Open in browser

```
http://localhost:5000
```

---

## Docker Deployment

Build Docker image

```
docker build -t jobtracker .
```

Run container

```
docker run -p 5000:5000 jobtracker
```

Open in browser

```
http://localhost:5000
```

---

## Kubernetes Deployment

Apply deployment

```
kubectl apply -f deployment.yaml
```

Apply service

```
kubectl apply -f service.yaml
```

Check running pods

```
kubectl get pods
```

Check services

```
kubectl get services
```

---

## Database

The project uses SQLite database.

Table: **users**

* id
* username
* password

Table: **applications**

* id
* company_name
* role
* status
* applied_date
* location

---

## Future Improvements

* User registration system
* Email notifications for interviews
* Resume upload feature
* Analytics dashboard
* Cloud deployment (AWS / Azure)

---

## Author

Kushagra Kushwaha
Computer Science Student

---

## License

This project is for educational and academic purposes.
