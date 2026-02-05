from transformers import AutoFeatureExtractor, AutoModelForAudioClassification

model_name = "facebook/wav2vec2-base"

print("Downloading wav2vec2 model...")
feature_extractor = AutoFeatureExtractor.from_pretrained(model_name)
model = AutoModelForAudioClassification.from_pretrained(model_name, num_labels=2)

print("Saving model to model/ folder...")
model.save_pretrained("model/")
feature_extractor.save_pretrained("model/")

print("Model saved successfully!")

