# FROM python:3.12.13-bookworm
# RUN pip install uv
# COPY . /app
# WORKDIR /app
# RUN uv pip install --system flask
# CMD python app.py

FROM python:3.12-slim

WORKDIR /code

ENV FLASK_RUN_HOST=0.0.0.0
ENV FLASK_APP=app2.py

COPY . .

RUN pip install -r requirements.txt

EXPOSE 5000

CMD ["flask", "run"]
# CMD python app.py