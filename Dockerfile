# Python base image
FROM python:3.11 

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# The working directory in the container
WORKDIR /usr/src/app

# Copy the requirements file and install dependencies
COPY requirements.txt ./

# Install dependencies
RUN pip install -r requirements.txt

# Copy the entire Django project into the container
COPY . .

# Expose the port where Django will run
EXPOSE 0:8000

# Command to run the Django development server (for development)
CMD [ "python", "manage.py", "runserver", "0.0.0.0:8000" ]