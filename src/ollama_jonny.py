import ollama
from logger import logger

log = logger()

class JonnyOllama:

    def create_text(self, word_1: dict, word_2: dict, word_3: dict, word_4: dict, word_5: dict) -> str | None:
        """Creates with the five vocabularies the text."""
        words = [word_1, word_2, word_3, word_4, word_5]
        english_words = [word["Englisch"] for word in words]
        words_comma = ", ".join(english_words)
        try:
            self.res = ollama.chat(
                model="jonny",
                messages=[
                        {"role": "user", "content":
                            f"Create a text with the words: {words_comma}"},
                        ]
            )
            text = self.res["message"]["content"]
            return text

        except ollama.ResponseError as e:
            log.logger.error(f"Ollama-Fehler: {e}")
            return None

        except Exception as e:
            log.logger.exception(f"Unerwarteter Fehler: {e}")
            return None






