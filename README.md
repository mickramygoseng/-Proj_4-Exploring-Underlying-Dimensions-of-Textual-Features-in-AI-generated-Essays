# Exploring Underlying Dimensions of Textual Features in AI-generated Essays 

This repository contains a Python pipeline for the automated and controlled generation of text samples from various AI models via [openrouter.ai](https://openrouter.ai/), The project was developed as part of our undergraduate research requirement under our course subject "Applied Multivariate Analysis"

The primary objective of this project is to support the automated generation, analysis, and organization of textual data for research involving AI-generated essays while ensuring the replicability and reproducibility of the study.

## About the Project

This project was built using **Python** as the primary programming language along with libraries such as **Pandas**, **nlp**, **textstats**, **statistics** and **scikit-learn**, The goal of this repository is to support the following use cases:

- To provide a reliable pipeline for generating text samples from various AI-models
- To aid future researches in similar field
- To aid the means of our own research entitled "Exploring Underlying Dimensions of Textual Features in AI-generated Essays"
- To ensure replicability of our research endavor

This pipeline was designed to send API requests via [openrouter.ai](https://openrouter.ai/) to three distinct AI models: *GPT-4o-mini*,*DeepSeek-Chat*, and *Gemini 2.5-Flash*. The calculation of the observed variables was then handled automatically within the same pipeline right after each essay was generated, The following figure illustrates the complete structure and sequence of the described pipeline:

<img src="figures\figure_1.png" alt="figure_1">

## Features

The following are the capabilities and features of this Python pipeline:

- Automated generation of text samples from multiple AI models supported by OpenRouter
- Automated cleaning and preprocessing of raw API-generated text responses
- Automated extraction and calculation of numerous textual features
- Automated API key rotation for request management
- Well engineered error handlers


## Installation

For those who are interested to use this python pipeline, the following are the step-by-step procedure detailing the installation procedure to install this pipeline in your own device

**Step 1:** Clone the repository
```
git clone https://github.com/mickramygoseng/-Proj_4-Exploring-Underlying-Dimensions-of-Textual-Features-in-AI-generated-Essays.git
```

**Step 2:** Install dependencies
```
pip install requirements.txt
```

**Step 3:** Install NLTK packages
```
run the download_nltk_pack.py
```
**NOTE:** you only do this **once**

**Step 4:** Get openrouter.ai keys
```
get openrouter.ai API keys and put them in KEYS.json
```

## About Us

We are a group of 3rd year BS Applied Mathematics students from Cavite State University - Don Severino Delas Alas Campus

This project was developed not only to support our undergraduate research efforts but also to contribute a reusable and research-oriented pipeline for future researchers interested in AI-generated textual analysis.
