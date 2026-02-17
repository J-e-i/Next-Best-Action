from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import asyncio
import uvicorn

# Import our modules
from backend.speech import SpeechTranscriber
from backend.sentiment import SentimentAnalyzer
from backend.intent import IntentClassifier
from backend.actions import ActionEngine

# Global instances
transcriber = None
sentiment_analyzer = None
intent_classifier = None
action_engine = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    global transcriber, sentiment_analyzer, intent_classifier, action_engine
    
    print("Initializing components...")
    
    # Initialize implementation classes
    transcriber = SpeechTranscriber()
    transcriber.start()
    
    sentiment_analyzer = SentimentAnalyzer()
    intent_classifier = IntentClassifier()
    action_engine = ActionEngine()
    
    print("System ready.")
    
    yield
    
    # Shutdown
    print("Shutting down...")
    transcriber.stop()

app = FastAPI(lifespan=lifespan)

# CORS
origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "*" 
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/analyze")
async def analyze():
    # 1. Get latest transcript
    transcript = transcriber.get_transcript()
    
    if not transcript:
        return {
            "transcript": "",
            "sentiment": "neutral",
            "sentiment_confidence": 0.0,
            "intent": "general_inquiry",
            "intent_confidence": 0.0,
            "action": "Listening...",
            "risk_level": "low",
            "suggested_response": "Waiting for input..."
        }

    # 2. Analyze Sentiment
    sent_result = sentiment_analyzer.analyze(transcript)
    
    # 3. Detect Intent
    # Simple keyword matching for now
    intent_result = intent_classifier.predict(transcript)
    
    # 4. Determine Action
    # intent_classifier now returns 'data' which has 'intent' and 'all_intents' 
    primary_intent = intent_result["intent"]
    
    action_result = action_engine.determine_action(
        intent=primary_intent,
        sentiment=sent_result["sentiment"],
        sentiment_score=sent_result["score"]
    )
    
    # Construct Response
    return {
        "transcript": transcript,
        "sentiment": sent_result["sentiment"],
        "sentiment_confidence": sent_result["score"],
        "intent": primary_intent,
        "intent_confidence": intent_result["confidence"],
        "detected_intents": intent_result.get("all_intents", []), # New field
        "action": action_result["action"],
        "risk_level": action_result["risk_level"],
        "suggested_response": action_result["suggested_response"]
    }

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8003, reload=True)
