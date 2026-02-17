# Nginx Reverse Proxy with Docker 

A simple implementation of Nginx as a reverse proxy with rate limiting, Docker containerization,cand a Python Flask backend. 

## Features 

- **Reverse Proxy**: Nginx forwards API requests to backend Flask application                            
  - **Rate Limiting**: 10 requests per second per IP address with burst handling                           
  - **Docker Compose**: Multi-container orchestration                                                      
  - **Static File Serving**: Landing page served by Nginx                                     
  - **Proxy Headers**: Proper client IP tracking and forwarding                                            
  - **Production Ready**: Uses gunicorn WSGI server for Flask backend                                      
  - **Security**: Backend port not exposed externally, only accessible via Nginx 

## Requirments

-- Docker 19.03.0 or higher
-- Docker Compose 1.27.0 or higher

### Running the Project

1. Clone this repo and navigate to it:

2. Start everything:
docker-compose up --build

3. Open your browser and go to:
-  http://localhost - You'll see the landing page
-  http://localhost/api/health - Health check from the backend 
-  http://localhost/api/info - Shows backend info and your IP
-  http://localhost/api/data - Sample data endpoint

4. When you're done: 
docker-compose down

To see the rate limiting in action:
for i in {1..15}; do curl -s http://localhost/api/data; echo; done



Feel free to clone this, break it, improve it, or whatever else you want to do!

