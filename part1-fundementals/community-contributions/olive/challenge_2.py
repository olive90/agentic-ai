import os
from dotenv import load_dotenv
import utils
from models.CustomerReview import CustomerReview
from models.EvaluateResponse import EvaluateResponse
from models.ReviewResponse import ReviewResponse

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# check if API keys are set
if not GEMINI_API_KEY:
    raise ValueError("Missing Gemini API key")
if not GROQ_API_KEY:
    raise ValueError("Missing Groq API Key")

message = "I want you to generate a customer product review for a product purchase from online shop."
message += "The review should contain about the product quality, the service of the platform, delivery duration, etc."
message += "Please ensure the review should not be too long. It should be concise and specific."

product_review = utils.structured_output(GEMINI_API_KEY, message, CustomerReview)

print(f"### Product Review:\n{product_review.review}")
print(f"### Sentiment:{product_review.sentiment.value}")

# Respond to the review
response_message = "You are to respond to the review with a resolution for the following customer product review."
response_message += "You should respond based on the positive, negative or neutral classification of the review."
response_message += f"Review: {product_review.review}"
response_message += f"Sentiment: {product_review.sentiment.value}"

review_response = utils.structured_output(GEMINI_API_KEY, response_message, ReviewResponse)

print(f"### Review Response:\n{review_response.response}")
print(f"### Response Type:{review_response.response_type.value}")
print(f"### Resolution Time:{review_response.resolution_time}")

# messages list
evaluate_message = "You are to evaluate the proposed resolution for the following customer product review."
evaluate_message += "You will determine if the proposed resolution is appropriate for the review and sentiment level."
evaluate_message += "You will also determine the quality of the response"
evaluate_message += f"Review: {product_review.review}"
evaluate_message += f"Sentiment: {product_review.sentiment.value}"
evaluate_message += f"Review Response: {review_response.response}"
evaluate_message += f"Response Type: {review_response.response_type.value}"
evaluate_message += f"Proposed Resolution {review_response.resolution_time}"

evaluate_response = utils.structured_output(GEMINI_API_KEY, response_message, EvaluateResponse)

print(f"### Evaluation Result:{evaluate_response.evaluation_result.value}")
print(f"### Response Quality:{evaluate_response.quality.value}")



