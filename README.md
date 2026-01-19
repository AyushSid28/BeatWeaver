Music Composer

OVERVIEW

Music Composer is an AI-powered web application that generates original music compositions based on user descriptions. The system uses large language models to create melodies, harmonies, and rhythms, then synthesizes them into playable audio files. Users can specify musical styles including Classical, Jazz, Sad, Heartbreak, and Happy, and provide natural language descriptions of the desired music.

The application follows a modular architecture where the LLM generates musical notation in stages: first creating a melody from user input, then generating complementary harmony and rhythm patterns, and finally adapting the composition to the selected musical style. The generated notes are converted to audio frequencies and synthesized into WAV format for playback.

TECHNOLOGY STACK

Frontend: Streamlit
Backend: Python 3.11
AI/ML: LangChain, Groq API (Llama3-8b-8192 model)
Music Processing: music21, synthesizer
Audio Processing: scipy, numpy
Deployment: Docker, Kubernetes
Environment Management: python-dotenv

KEY FEATURES

- Natural language music generation from text descriptions
- Multiple musical style adaptation (Classical, Jazz, Sad, Heartbreak, Happy)
- Multi-stage composition pipeline (melody, harmony, rhythm generation)
- Real-time audio synthesis and playback
- Web-based user interface with interactive controls

INSTALLATION

1. Install dependencies: pip install -r requirements.txt
2. Set up environment variables: Create .env file with GROQ_API_KEY
3. Run application: streamlit run app.py

DEPLOYMENT

The application includes Docker and Kubernetes configurations for containerized deployment. The Dockerfile sets up a Python 3.11 environment and exposes the Streamlit application on port 8501.

