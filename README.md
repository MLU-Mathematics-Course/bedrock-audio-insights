# Bedrock Audio Insights - Project 2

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

# Git commands at start
cd ~/bedrock-audio-insights
git pull --ff-only
git status

# after changes
git status
git add <filename>
git commit -m "Describe your changes"
git push

# verify repo

git remote -v
git branch -vv



bedrock-audio-insights/
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
├── github-project-tickets.csv
├── import_tickets.py
├── src/
│   ├── step4_preprocess.py
│   └── step5_bedrock.py
└── data/                     # Local only
