# src/api/notifications.py

from fastapi import APIRouter, status, HTTPException
from ..models import NotificationRequest
import uuid # Used to generate a unique ID for the notification

router = APIRouter()

@router.post("/send", status_code=status.HTTP_202_ACCEPTED)
def send_notification(request: NotificationRequest):
    """
    Accepts a notification request and queues it for processing.
    This simulates the "API Gateway" passing the request to the "Orchestrator".
    """
    # A notification must have either a template or a direct message
    if not request.templateId and not request.message:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Request must contain either a 'templateId' or a 'message'."
        )

    notification_id = str(uuid.uuid4())
    
    # --- THIS IS WHERE THE MAGIC WILL HAPPEN LATER ---
    # For now, we just print to the console.
    # In the next steps, this is where you'll:
    # 1. Save the notification to the MySQL database.
    # 2. Push the notification_id to the RabbitMQ queue.
    print(f"Received notification {notification_id} for channel '{request.channel}'. Queuing for delivery.")
    # ------------------------------------------------

    return {
        "status": "queued",
        "notificationId": notification_id,
        "details": f"Notification for {len(request.recipients)} recipients has been accepted."
    }