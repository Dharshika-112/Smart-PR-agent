import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

# Get Twilio credentials from environment
TWILIO_SID = os.environ.get("TWILIO_ACCOUNT_SID")
TWILIO_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_FROM = "whatsapp:+14155238886"  # Twilio Sandbox


def send_whatsapp_message(message_text, to_phone):
    """Send WhatsApp message via Twilio"""
    try:
        if not TWILIO_SID or not TWILIO_TOKEN:
            return False, "Twilio credentials missing in .env"
        
        # Clean and format phone number
        to_phone = to_phone.strip()
        if not to_phone.startswith("whatsapp:"):
            to_phone = f"whatsapp:{to_phone}"
        
        # Remove spaces from phone number
        to_phone = to_phone.replace(" ", "")
        
        # Create Twilio client
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        
        # Send message
        message = client.messages.create(
            body=message_text,
            from_=TWILIO_WHATSAPP_FROM,
            to=to_phone
        )
        
        return True, f"Message sent! SID: {message.sid}"
    except Exception as e:
        return False, f"Error: {str(e)}"


def send_interview_questions(questions_list, project_name, phone_number):
    """Send formatted interview questions via WhatsApp"""
    try:
        if not TWILIO_SID or not TWILIO_TOKEN:
            return False, "Twilio not configured"
        
        # Format questions
        questions_text = "\n".join([
            f"{i+1}. {q.strip()}" 
            for i, q in enumerate(questions_list) 
            if q.strip()
        ])
        
        message_body = f"Interview Questions - {project_name}\n\n{questions_text}\n\nPlease reply with your answers!"
        
        return send_whatsapp_message(message_body, phone_number)
    except Exception as e:
        return False, f"Error: {str(e)}"
