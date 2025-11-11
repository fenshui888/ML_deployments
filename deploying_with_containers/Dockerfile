FROM python:3.11-slim

RUN adduser --disabled-password --gecos '' ml-api-user

WORKDIR /opt/houseprice_api

COPY ./houseprice_api /opt/houseprice_api

RUN pip install --no-cache-dir --upgrade pip

RUN pip install --no-cache-dir -r requirements.txt

RUN chmod +x ./run.sh && chown -R ml-api-user:ml-api-user .

USER ml-api-user

EXPOSE 8001

CMD ["bash", "./run.sh"]
