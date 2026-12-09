# Bedrock Audio Insights

Serverless audio conversation analysis on AWS using
Amazon Transcribe, Amazon Bedrock, AWS Step Functions,
FastAPI, and AWS CDK.

## Project Architecture

Planned architecture:
- Amazon S3
- Amazon Transcribe
- Amazon Bedrock
- AWS Step Functions
- FastAPI
- AWS CDK

## Installation

pip install -r requirements.txt

## Run the Application

From the project root:

cd src
python3 step4_preprocess.py
python3 step5_bedrock.py

## Security

Local audio files, transcripts, generated outputs,
and credentials are excluded from version control.

## Project Status

Preprocessing and Bedrock summarization implemented.
Additional infrastructure and API development planned.
