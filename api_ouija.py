#!/usr/bin/env python3
# API Documentation Ouija Board - Because sometimes you need spiritual guidance
# When the docs are ghosts and the endpoints are haunted

import random
import json
import sys

class APIOuija:
    def __init__(self):
        self.spirits = [
            "The Ghost of Deprecated Endpoints",
            "The Spirit of Missing Parameters",
            "The Phantom of 500 Errors",
            "The Specter of Rate Limiting",
            "The Poltergeist of Pagination"
        ]
        
    def ask(self, question):
        """Ask the board about your API woes. Results are 100% accurate*"""
        print(f"\n🔮 Ouija Board hears: '{question}'")
        print(f"👻 Consulting: {random.choice(self.spirits)}")
        
        # The board always has opinions
        responses = [
            "The endpoint is probably /api/v2/{resource}, but could be /v3/{resource}",
            "Add 'X-API-Key' header. Or maybe 'Authorization: Bearer'. Or both.",
            "Response will be JSON. Unless it's XML. Or plain text with no structure.",
            "Pagination? Use 'page' and 'limit'. Or 'offset' and 'count'. Or cursor.",
            "It returns 200 on success. Or 201. Or 204. The docs don't specify.",
            "Error responses are in the 'error' field. Or 'message'. Or 'detail'.",
            "Rate limit: 100 requests/minute. Or per hour. The headers will tell you."
        ]
        
        answer = random.choice(responses)
        print(f"📜 The board says: {answer}")
        print(f"* Accuracy not guaranteed. Actually, guaranteed to be wrong 50% of the time.")
        return answer
    
    def divine_endpoint(self, resource):
        """Let the spirits guess your endpoint structure"""
        patterns = [
            f"/api/{resource}",
            f"/api/v1/{resource}",
            f"/{resource}/v2",
            f"/rest/{resource}s",  # Because plurals are also a mystery
            f"/graphql"  # When you're really feeling lucky
        ]
        return random.choice(patterns)

if __name__ == "__main__":
    board = APIOuija()
    
    print("📡 API Documentation Ouija Board 📡")
    print("Ask your question or press Enter for random API despair:")
    
    try:
        question = input("> ").strip()
        if not question:
            questions = [
                "Where are the authentication docs?",
                "What's the rate limit?",
                "How do I paginate?",
                "Why does this return 400?"
            ]
            question = random.choice(questions)
            print(f"(Asking: '{question}')")
        
        board.ask(question)
        
        # Bonus: Guess an endpoint
        if random.random() > 0.5:
            resources = ["users", "posts", "data", "stuff"]
            print(f"\n✨ Bonus divination: Try endpoint: {board.divine_endpoint(random.choice(resources))}")
            
    except KeyboardInterrupt:
        print("\n👋 Goodbye! May your API calls be less haunted.")
        sys.exit(0)