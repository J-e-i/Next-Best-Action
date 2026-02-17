from typing import List, Dict, Tuple

class IntentClassifier:
    def __init__(self):
        # 1. Define Keyword Bank
        self.intents = {
            "pricing_query": [
                "price", "pricing", "cost", "charges", "subscription", "monthly fee",
                "yearly plan", "annual cost", "discount", "offer", "promo", "coupon",
                "promo code", "hidden charges", "extra charges", "billing amount",
                "invoice", "emi", "installment", "upgrade cost", "downgrade cost",
                "plan comparison", "best plan", "cheapest plan", "premium plan",
                "free trial", "trial period", "cancellation fee", "too high"
            ],
            "billing_issue": [
                "wrong charge", "double charged", "incorrect billing", "unexpected charge",
                "transaction failed", "payment failed", "payment declined",
                "refund not received", "pending payment", "auto debit", "auto renewal",
                "overcharged", "billing dispute", "invoice mismatch", "unauthorized charge"
            ],
            "refund_request": [
                "refund", "money back", "cancel subscription", "cancel order",
                "return policy", "how to cancel", "cancellation process", "refund status",
                "refund timeline", "refund not processed", "partial refund", "exchange",
                "replace product", "return"
            ],
            "order_issue": [
                "where is my order", "delivery status", "tracking number", "shipment delay",
                "late delivery", "wrong item", "damaged product", "missing item",
                "order not received", "reschedule delivery", "delivery failed",
                "address change", "courier problem", "order misplaced", "lost order",
                "didn't arrive", "not delivered", "orders", "order status", "my order"
            ],
            "technical_issue": [
                "not working", "app crashing", "website down", "login issue",
                "can't login", "forgot password", "reset password", "otp not received",
                "verification failed", "error message", "bug", "glitch", "slow performance",
                "server error", "app freezing", "account locked", "cannot access account"
            ],
            "product_inquiry": [
                "product details", "specifications", "features", "how does it work",
                "compatibility", "integration", "api support", "demo", "trial demo",
                "documentation", "onboarding", "setup process", "installation",
                "customization", "comparison", "roadmap", "future updates",
                "how to", "guide", "what is", "can i"
            ],
            "upsell_opportunity": [
                "enterprise plan", "bulk pricing", "custom pricing", "team plan",
                "multi user", "add users", "scalability", "performance upgrade",
                "premium features", "add-on", "add feature", "advanced analytics",
                "sla", "priority support"
            ],
            "complaint": [
                "very disappointed", "not happy", "worst experience", "unacceptable",
                "frustrated", "angry", "poor service", "terrible support",
                "waste of money", "switching to competitor", "bad experience",
                "unsatisfied", "complaint", "escalate", "speak to manager",
                "manager", "supervisor", "sucks", "upset", "bad"
            ],
            "positive_signal": [
                "works great", "love it", "very useful", "good experience",
                "satisfied", "happy with service", "recommend", "impressed",
                "good support", "like", "love", "great", "good"
            ],
            "urgent_issue": [
                "urgent", "immediately", "asap", "critical", "priority",
                "business impact", "system down", "production issue", "high priority"
            ],
            "signup_issue": [
                "sign up", "signup", "register", "registration", "create account",
                "new account", "join", "cannot sign up", "problem signing up",
                "issue signing up", "error signing up", "trouble signing up", "problem"
            ],
            "service_inquiry": [
                 "list services", "want services", "what services", "services", 
                 "options", "about services", "tell services", "tell me services", 
                 "your services", "service", "tell me about your services"
            ]
        }

        # 2. Conversational Boosters (increase score)
        self.boosters = [
            "i just wanted to check", "can you help me with", "i have a question about",
            "i'm facing an issue with", "it's not letting me", "i was charged but",
            "i don't understand why", "this keeps happening", "how long will it take",
            "is there any way to"
        ]

    def predict(self, text):
        if not text:
            return {"intent": "general_inquiry", "confidence": 0.0, "all_intents": []}

        text_lower = text.lower()
        scores = {intent: 0 for intent in self.intents}
        detected_keywords = []

        # 1. Keyword Matching
        for intent, keywords in self.intents.items():
            for keyword in keywords:
                if keyword in text_lower:
                    # Score calculation: +1 for match, +length bonus to favor specific phrases
                    scores[intent] += 1
                    detected_keywords.append(keyword)

        # 2. Booster Logic (Generic boost, naive implementation just increases base confidence)
        booster_found = any(b in text_lower for b in self.boosters)
        
        # 3. Urgency & Complaint Prioritization
        # If 'urgent_issue' or 'complaint' detected, they should weigh heavily
        if scores["urgent_issue"] > 0:
            scores["urgent_issue"] += 5  # Artificial boost
        
        if scores["complaint"] > 0:
             scores["complaint"] += 3

        # 4. Find Top Intents
        # Filter 0 scores
        active_intents = {k: v for k, v in scores.items() if v > 0}
        
        if not active_intents:
             # Default fallback
             return {"intent": "general_inquiry", "confidence": 0.0, "all_intents": []}

        # Sort by score
        sorted_intents = sorted(active_intents.items(), key=lambda item: item[1], reverse=True)
        
        primary_intent = sorted_intents[0][0]
        max_score = sorted_intents[0][1]
        
        # Calculate Confidence (0-100 normalized roughly)
        confidence = min(1.0, 0.6 + (max_score * 0.1))
        if booster_found:
            confidence = min(1.0, confidence + 0.1)

        return {
            "intent": primary_intent, 
            "confidence": confidence,
            "all_intents": [k for k, v in sorted_intents]
        }

if __name__ == "__main__":
    clf = IntentClassifier()
    print(clf.predict("I am very frustrated because my payment failed and I want a refund ASAP"))
