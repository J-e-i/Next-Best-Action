class ActionEngine:
    def __init__(self):
        pass

    def determine_action(self, intent, sentiment, sentiment_score):
        # Default
        action = "Continue standard engagement"
        risk_level = "low"
        suggested_response = "How can I help you?"

        # ----------------------------------------------------
        # 1. PRICING QUERY
        # ----------------------------------------------------
        if intent == "pricing_query" or intent == "pricing_concern":
            if sentiment == "negative":
                action = "Offer Retention Discount"
                risk_level = "medium"
                suggested_response = "I understand the price is a concern. To keep you with us, I can offer a 20% loyalty discount today."
            else:
                action = "Explain Plans & Value"
                risk_level = "low"
                suggested_response = "Our pricing reflects the premium features we provide. Let me walk you through the available plans."

        # ----------------------------------------------------
        # 2. BILLING ISSUE
        # ----------------------------------------------------
        elif intent == "billing_issue":
            action = "Review Transaction History"
            risk_level = "medium"
            suggested_response = "I can see that charge. let me pull up your transaction details to verify what happened."

        # ----------------------------------------------------
        # 3. REFUND REQUEST
        # ----------------------------------------------------
        elif intent == "refund_request" or intent == "return_request":
            action = "Process Refund/Return"
            risk_level = "medium"
            suggested_response = "I can help you with that refund request. Do you have your order number handy?"

        # ----------------------------------------------------
        # 4. ORDER ISSUE
        # ----------------------------------------------------
        elif intent == "order_issue" or intent == "order_inquiry" or intent == "shipping_issue":
            # Check for urgency keywords in intent itself if needed, but 'intent' param is just the string
            action = "Check Shipment Status"
            risk_level = "medium"
            suggested_response = "I will check the status of your delivery immediately. One moment please."

        # ----------------------------------------------------
        # 5. TECHNICAL ISSUE
        # ----------------------------------------------------
        elif intent == "technical_issue":
            action = "Troubleshoot Technical Issue"
            risk_level = "medium"
            suggested_response = "I'm sorry you're facing this technical glitch. Are you seeing any specific error message?"

        # ----------------------------------------------------
        # 6. PRODUCT INQUIRY
        # ----------------------------------------------------
        elif intent == "product_inquiry" or intent == "product_query":
            action = "Demo / Explain Feature"
            risk_level = "low"
            suggested_response = "That's a great question. Let me explain how that feature works..."

        # ----------------------------------------------------
        # 7. UPSELL OPPORTUNITY
        # ----------------------------------------------------
        elif intent == "upsell_opportunity" or intent == "positive_signal":
            action = "Propose Premium Upgrade"
            risk_level = "low"
            suggested_response = "Since you're interested in those features, our Enterprise plan might be a perfect fit. Would you like to hear about the benefits?"

        # ----------------------------------------------------
        # 8. COMPLAINT / URGENT
        # ----------------------------------------------------
        elif intent == "complaint" or intent == "escalation":
            action = "Escalate to Supervisor"
            risk_level = "high"
            suggested_response = "I sincerely apologize for the experience. I will escalate this to my manager immediately."

        elif intent == "urgent_issue":
            action = "Escalate to Priority Support"
            risk_level = "high"
            suggested_response = "I understand this is critical. I am flagging this for immediate resolution."

        # ----------------------------------------------------
        # 9. SERVICE INQUIRY
        # ----------------------------------------------------
        elif intent == "service_inquiry":
            action = "List Available Services"
            risk_level = "low"
            suggested_response = "We offer Premium Subscription, Enterprise Support, and Cloud storage integration. Which one would you like to know more about?"

        # ----------------------------------------------------
        # 10. DISCOUNT INQUIRY
        # ----------------------------------------------------
        elif intent == "discount_inquiry":
             action = "Check Active Offers"
             risk_level = "low"
             suggested_response = "We currently have a 10% seasonal discount available. Let me apply that for you."

        # ----------------------------------------------------
        # 11. GENERAL / CANCELLATION (Legacy)
        # ----------------------------------------------------
        elif intent == "cancellation_risk":
             action = "Escalate to Retention"
             risk_level = "high"
             suggested_response = "I understand you're considering cancelling. Let me connect you with a specialist to discuss options."
        
        elif intent == "modification_request":
             action = "Process Account Change"
             risk_level = "low"
             suggested_response = "We can certainly help update your account details. What specific change would you like to make?"

        # ----------------------------------------------------
        # 12. SIGNUP ISSUE
        # ----------------------------------------------------
        elif intent == "signup_issue":
             action = "Guide through Sign Up"
             risk_level = "low"
             suggested_response = "I apologize for the trouble. To create a new account, please click the 'Sign Up' button on the top right."

        return {
            "action": action,
            "risk_level": risk_level,
            "suggested_response": suggested_response
        }
