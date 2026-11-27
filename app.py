from flask import Flask, jsonify, request
from logging import basicConfig
import logging

from pipeline import content_pipeline # bring all the functions from the pipeline inside the app.py

app = Flask(__name__)

logging =basicConfig(
    level=logging.INFO,
    filename="logs/app.log",
    format="%(asctime)s - %(levelname)s - %(message)s"
)



@app.route("/")
def home():
    return "AI content pipeline is running"

@app.route("/generate", methods=["POST"])
def generate_content():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": 'Request body is required'}), 400

        topic = data.get("topic")

        if not topic:
            return jsonify({"error": "Topic is required"}), 400

        logging.info("Generating content for the topic: %", topic)


        result = content_pipeline(topic) # this send the topic to the pipeline and then receive output back and stores it in a variable called result.



        logging.info("Content generation completed")



        return jsonify(result),200


    except ValueError as e:

        logging.warning("Validation error: %s",e)

        return jsonify({"error": str(e)}),400

    except Exception as c:
        logging.exception("Unexpected error during the process of content generation")

        return jsonify({"error": "Internal server error"}), 500




if __name__ == "__main__":
    app.run(debug=True)