FROM python:3.10
RUN mkdir /app
WORKDIR /app/
ADD . /app/
RUN pip install -r requirements.txt
ENV FLASK_APP=app.py
CMD flask run -h 0.0.0 -p 5000