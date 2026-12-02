# System Architecture - Email Spam Detection System

```
[Email Corpus CSV] ---> [Text Tokenizer & Stopword Filter] ---> [Spam Probability Classifier]
                                                                        |
                                                                        v
[Spam Checker UI] <---> [FastAPI Endpoints (/classify-email)]
```
