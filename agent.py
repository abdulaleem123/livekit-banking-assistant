# worker.py
"""
LiveKit Agent Worker for Emily AI - Real Estate CRM Assistant
This is the actual worker that LiveKit will run to handle calls
"""

import asyncio
import logging
import os
import json
from typing import Optional
from dotenv import load_dotenv

from livekit import agents, rtc
from livekit.agents import cli, WorkerOptions
from livekit.plugins import openai, silero

# Import your custom prompts
from prompts import (
    GENERIC_INSTRUCTIONS,
    CALLER_INSTRUCTIONS_PERSONALIZED,
    WELCOME_MESSAGE,
    WELCOME_MESSAGE_PERSONALIZED,
    PROPERTY_INQUIRY_MESSAGE
)

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Main entrypoint function for LiveKit
async def entrypoint(ctx: agents.JobContext):
    """Main entrypoint that LiveKit will call"""
    
    logger.info(f"🤖 Emily AI Real Estate Agent starting for room: {ctx.room.name}")
    
    # Extract contact info from room metadata
    contact_name = None
    company_name = None
    
    if hasattr(ctx.room, 'metadata') and ctx.room.metadata:
        try:
            metadata = json.loads(ctx.room.metadata)
            contact_name = metadata.get('contact_name')
            company_name = metadata.get('company_name')
            logger.info(f"Found contact info - Name: {contact_name}, Company: {company_name}")
        except Exception as e:
            logger.warning(f"Could not parse room metadata: {e}")
    
    # Connect to the room
    await ctx.connect()
    logger.info("Emily connected to room")
    
    # Get the appropriate instructions from your prompts.py
    if contact_name and company_name:
        system_instructions = CALLER_INSTRUCTIONS_PERSONALIZED.format(
            contact_name=contact_name,
            company_name=company_name
        )
        initial_message = WELCOME_MESSAGE_PERSONALIZED.format(
            contact_name=contact_name
        )
    else:
        system_instructions = GENERIC_INSTRUCTIONS
        initial_message = WELCOME_MESSAGE
    
    # Add multilingual capability to instructions
    multilingual_note = "\n\nIMPORTANT: You can speak multiple languages. If the person responds in Arabic, Hindi, Urdu, Spanish, French, or any other language, respond in their language while maintaining your personality and following the same conversation flow."
    system_instructions += multilingual_note
    
    logger.info(f"Emily's initial message: {initial_message}")
    logger.info(f"Using {len(system_instructions)} character instructions from prompts.py")
    logger.info("🌍 Emily supports MULTILINGUAL conversations - Auto-detecting language!")
    logger.info("🚀 Using OpenAI REALTIME API for SUPER FAST responses!")
    
    # Create Agent with FAST REALTIME MODEL for instant responses! 🚀
    agent = agents.Agent(
        instructions=system_instructions,  # Your full real estate CRM instructions
        llm=openai.realtime.RealtimeModel(
            voice="alloy",  # Female voice for Emily
            api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.7,
            modalities=["text", "audio"]  # Support both text and audio
        )
    )
    
    # Create FAST Emily AI session with Realtime API
    session = agents.AgentSession(
        vad=silero.VAD.load(),  # Keep VAD for voice detection
        # No STT/TTS needed - Realtime model handles speech-to-speech directly! 🎯
    )
    
    # Start the session with Emily's agent and custom instructions
    await session.start(agent=agent, room=ctx.room)
    logger.info("✅ Emily AI REALTIME session started with YOUR CUSTOM PROMPTS from prompts.py!")
    logger.info("🚀 SUPER FAST responses enabled with OpenAI Realtime API!")
    
    # Wait a moment for audio to connect, then make Emily speak first!
    await asyncio.sleep(1.0)  # Shorter wait since realtime is faster
    
    # Make Emily start the conversation with YOUR greeting (realtime optimized)
    logger.info(f"🗣️ Emily saying: {initial_message}")
    await session.generate_reply(instructions=f"Say exactly: '{initial_message}' and wait for response.")
    
    # Handle participant events
    @ctx.room.on("participant_connected")
    def on_participant_connected(participant: rtc.RemoteParticipant):
        logger.info(f"📞 Human participant connected: {participant.identity}")

    @ctx.room.on("participant_disconnected")
    def on_participant_disconnected(participant: rtc.RemoteParticipant):
        logger.info(f"📞 Participant disconnected: {participant.identity}")

    # Keep Emily active and responsive - don't close the session immediately
    logger.info("Emily AI REALTIME session running... Ready for SUPER FAST responses to human!")
    
    # Wait for the room to be empty before closing
    while ctx.room.remote_participants:
        await asyncio.sleep(1.0)
    
    logger.info("All participants left, closing Emily session")
    await session.aclose()

# Test function to verify your prompts are working
async def test_prompts():
    """Test function to verify your prompts.py is working correctly"""
    print("🧪 Testing Emily's prompts from prompts.py...")
    
    # Test generic version
    generic_instructions = GENERIC_INSTRUCTIONS
    generic_welcome = WELCOME_MESSAGE
    print(f"✅ Generic Initial Message: {generic_welcome}")
    print(f"✅ Generic Instructions Preview: {generic_instructions[:200]}...")
    
    # Test personalized version  
    personalized_instructions = CALLER_INSTRUCTIONS_PERSONALIZED.format(
        contact_name="Ahmed Hassan", 
        company_name="Dubai Real Estate Group"
    )
    personalized_welcome = WELCOME_MESSAGE_PERSONALIZED.format(contact_name="Ahmed Hassan")
    print(f"✅ Personalized Initial Message: {personalized_welcome}")
    print(f"✅ Personalized Instructions Preview: {personalized_instructions[:200]}...")
    
    # Test message handler
    test_message = "Hello, yes this is the manager speaking"
    response_context = PROPERTY_INQUIRY_MESSAGE(test_message)
    print(f"✅ Message Handler Test: {response_context[:200]}...")
    
    print("🎉 All prompts.py tests passed! Emily is ready for real estate CRM calls!")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        # Test the prompts
        asyncio.run(test_prompts())
    else:
        # Run as LiveKit worker
        print("🤖 Starting Emily AI Worker with Real Estate CRM Prompts...")
        print("📞 Emily will use YOUR CUSTOM INSTRUCTIONS from prompts.py")
        print("🎯 Target: UAE Real Estate Agencies")
        print("📋 Goal: Book 15-minute online demos")
        print("🌍 MULTILINGUAL: Emily can speak English, Arabic, Hindi, Urdu, Spanish, French, and more!")
        print("🚀 SUPER FAST: Using OpenAI Realtime API for instant responses!")
        cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))