# Azure Serverless File Processing Pipeline

A serverless file-processing pipeline built with **Azure Functions**, **Python**, and **Azure Blob Storage**.  
The project automatically processes uploaded text files and generates structured JSON output using an event-driven cloud workflow.

## Project Overview

This project demonstrates a serverless automation pipeline on Microsoft Azure. When a user uploads a `.txt` file to the `incoming` container in Azure Blob Storage, an Azure Function is triggered automatically. The function reads the uploaded file, calculates basic file statistics, and saves the result as a JSON file in the `processed` container.

## Architecture

```text
User uploads .txt file
        ↓
Azure Blob Storage container: incoming
        ↓
Azure Function Blob Trigger
        ↓
Python file processing
        ↓
Azure Blob Storage container: processed
        ↓
Generated JSON result
