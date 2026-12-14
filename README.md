<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=27&duration=3000&pause=800&color=FFB6C1&center=true&vCenter=true&width=800&lines=Maize+Disease+Detection;Spotting+crop+disease+from+a+leaf+photo;Deep+learning%2C+live+and+deployed" alt="Typing title" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" />
  <img src="https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
</p>

<p align="center">
  <a href="https://crop-disease-detection-gwtyaksaojbgp8nadebjyk.streamlit.app/"><b>🌽 Live app</b></a>
</p>

<br />

<p align="center"><b>The question</b></p>

<p align="center">
Crop disease quietly destroys harvests, and by the time a farmer spots it, it is often too late.<br />
So can a model look at a photo of a maize leaf and name the disease? This project does exactly that.
</p>

<hr />

<p align="left"><b>🧠 &nbsp; How it works</b></p>

A deep learning image classifier, built up step by step:

1. Load and explore a labelled dataset of maize leaf photos.
2. Build a Convolutional Neural Network (CNN) from scratch, then watch it overfit.
3. Improve it with transfer learning on MobileNetV2, plus data augmentation, dropout and early stopping.
4. Serve the trained model as a live web app on Streamlit.

<p align="left"><b>📊 &nbsp; What it predicts</b></p>

From a single leaf photo, it classifies one of four states:

- Common Rust
- Blight
- Gray Leaf Spot
- Healthy

<p align="left"><b>🎯 &nbsp; Results</b></p>

The transfer-learning model reaches about **92% accuracy** on unseen leaves, a big jump over the from-scratch version, with the overfitting gap closed by augmentation and dropout.

<hr />

<p align="left"><b>✅ &nbsp; Where the project stands</b></p>

- [x] Getting and exploring the image data
- [x] Building a CNN from scratch
- [x] Diagnosing and understanding overfitting
- [x] Improving with transfer learning (MobileNetV2)
- [x] Augmentation, dropout and early stopping
- [x] Evaluating the model
- [x] Deploying a live web app

<p align="left"><b>🗂️ &nbsp; Project layout</b></p>

```
crop-disease-detection/
├── notebooks/                   Colab notebook: data, model, training
├── app.py                       the Streamlit web app
├── maize_disease_model.keras    the trained model
├── class_names.json             the four class names
├── requirements.txt
└── README.md
```

<p align="left"><b>▶️ &nbsp; Running it</b></p>

- Open the **Live app** link above, upload a maize leaf photo, and get the prediction.
- The full data and model work lives in the notebook under `notebooks/`.

<hr />

<p align="left"><b>🙏 &nbsp; Credits</b></p>

Dataset: Corn or Maize Leaf Disease Dataset by smaranjitghose on Kaggle, derived from PlantVillage and PlantDoc.
Base model: MobileNetV2, pretrained on ImageNet.
