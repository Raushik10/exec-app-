FROM python:3.7.3-alpine3.9

WORKDIR /app

ADD . . 

COPY requirements.txt .
RUN pip install --upgrade pip \
    && pip install -r requirements.txt


CMD ["python", "app.py"]