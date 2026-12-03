<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero.png" />
    <img src="assets/hero.gif" width="100%" alt="Duy’s AI Workshop — Nguyễn Bảo Duy, AI student at HUFLIT. An original pixel robot explores a colourful floating AI workshop." />
  </picture>
</p>

<p align="center">
  <a href="#selected-projects">Projects</a> &nbsp; / &nbsp;
  <a href="#tech-stack">Tech stack</a> &nbsp; / &nbsp;
  <a href="mailto:baoduynguyen1612@gmail.com">Email me</a>
</p>

I'm **Nguyễn Bảo Duy**, a third-year Artificial Intelligence student at **HUFLIT** in Ho Chi Minh City. Python is my main language. I like working through the whole path from a dataset to a model and an application I can demonstrate.

My recent work includes product recommendations, vehicle detection in video, and multi-label emotion classification. I'm looking for **part-time AI opportunities in Ho Chi Minh City or remotely**.

## Selected projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/dzyuu1612/ecommerce-product-recommender"><img src="assets/recommender.png" width="100%" alt="Product Recommender — sequence ranking, FastAPI and an operations console" /></a>
<p>A laptop-scale recommendation system with shopper events, time-aware features, PyTorch ranking, A/B routing and drift monitoring.</p>
<p><a href="https://github.com/dzyuu1612/ecommerce-product-recommender">Explore the project ↗</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/dzyuu1612/TransDetect-Vid"><img src="assets/vision.png" width="100%" alt="TransDetect-Vid — vehicle detection with OpenCV and YOLO11n" /></a>
<p>A video dashboard comparing classical image processing with YOLO11n vehicle detection, including frame annotations and evaluation scripts.</p>
<p><a href="https://github.com/dzyuu1612/TransDetect-Vid">Explore the project ↗</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/dzyuu1612/goemotions-multilabel-classification"><img src="assets/emotions.png" width="100%" alt="GoEmotions — multi-label NLP, model comparison and threshold analysis" /></a>
<p>Shared HUFLIT coursework, linked through my fork. Compare TF-IDF, zero-shot and fine-tuned Transformers, then inspect rare labels and threshold trade-offs.</p>
<p><a href="https://github.com/dzyuu1612/goemotions-multilabel-classification">Explore the experiments ↗</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/dzyuu1612/AI-calories-trackin-demo"><img src="assets/calories.png" width="100%" alt="AI Calories — a Kotlin and Jetpack Compose application using the Gemini API" /></a>
<p>A personal Android demo connecting a food photo to Gemini, parsing structured nutrition estimates and displaying meal logs in Compose.</p>
<p><a href="https://github.com/dzyuu1612/AI-calories-trackin-demo">Explore the application ↗</a></p>
</td>
</tr>
</table>

<details>
<summary><b>Follow the project pipelines</b></summary>

### Product Recommender

Shopper events → SQLite event log → time-aware features → PyTorch ranking → FastAPI recommendations.

The storefront and operations console let me inspect events, A/B routing and drift. This is a laptop-scale demo. Real conversion lift still needs a customer experiment. [Source and architecture](https://github.com/dzyuu1612/ecommerce-product-recommender)

### TransDetect-Vid

Video → frames → classical processing or YOLO11n → boxes and labels → annotated-frame evaluation.

The classical branch uses grayscale, histogram equalisation, filtering, Sobel edges and contours. The YOLO branch detects vehicle classes. Results depend on footage and annotation quality. [Evaluation files](https://github.com/dzyuu1612/TransDetect-Vid/tree/main/evaluation)

### GoEmotions

English comment → tokenizer → classifier scores → validation-selected thresholds → emotion labels.

Shared coursework comparing TF-IDF, BART-MNLI, BERT, RoBERTa and DistilBERT. Lower thresholds can recover rare labels and also increase false positives. [Saved experiments and CSV results](https://github.com/dzyuu1612/goemotions-multilabel-classification/tree/main/experiments/threshold_error_20261110)

### AI Calories

Food photo → Base64 and prompt → Gemini API → nutrition JSON → Compose meal log.

The app explores API integration and structured output. Portion size and image quality affect nutrition estimates, and API availability affects the demo. [Application source and setup](https://github.com/dzyuu1612/AI-calories-trackin-demo)

</details>

## Tech stack

<p>
  <img src="assets/tech-stack.png" width="100%" alt="Python, PyTorch, pandas, NumPy, scikit-learn, Hugging Face, OpenCV, YOLO, CVAT, FastAPI, Gemini API, Kotlin, Jetpack Compose, SQLite, Git and Jupyter." />
</p>

| Area | Hands-on experience |
| :--- | :--- |
| **Machine learning** | Python, NumPy, pandas, scikit-learn, Logistic Regression, Random Forest, HistGradientBoosting |
| **Deep learning & NLP** | PyTorch, Hugging Face Transformers, tokenization, multi-label classification, threshold selection and error analysis |
| **Computer vision** | OpenCV, YOLO, video processing, image annotation with CVAT |
| **Applications** | FastAPI, Gemini API integration, JSON, Kotlin and Jetpack Compose |
| **Also used in coursework** | C#, WinForms, basic ASP.NET, HTML and CSS |

More coursework includes [customer churn prediction](https://github.com/dzyuu1612/Telco-Customer-Churn-Duy-Tri) and a [C# prediction application](https://github.com/dzyuu1612/CancerPatientPredictv2), both shared projects linked through my forks.

## GitHub activity

<p>
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/activity.png" />
    <img src="assets/activity.gif" width="100%" alt="My contribution world — a pixel robot walks beneath Duy's real GitHub contribution calendar. The labelled colour scale shows contribution intensity." />
  </picture>
</p>

<sub>Generated from my GitHub contribution calendar. Updated daily by GitHub Actions.</sub>

## 💌 Let's work together

I'm interested in preparing data, evaluating models and integrating AI into applications. I welcome feedback and enjoy learning through a concrete task.

**[baoduynguyen1612@gmail.com](mailto:baoduynguyen1612@gmail.com)** &nbsp; · &nbsp; [My repositories](https://github.com/dzyuu1612?tab=repositories)
