# Custom Rick Roll Generator — Django Tutorial Series - Part 4

[![YouTube Channel](https://img.shields.io/badge/YouTube-@Beensauce-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@Beensauce)
[![Live Demo](https://img.shields.io/badge/Live_Demo-beensauce.pythonanywhere.com-4CAF50?style=for-the-badge&logo=python&logoColor=white)](https://beensauce.pythonanywhere.com/)
[![Django](https://img.shields.io/badge/Django-5.x-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)

> Watch the full tutorial on YouTube: [Episode 4 — Custom Save Function & Image Optimization](https://www.youtube.com/watch?v=YOUR_VIDEO_ID_HERE)

---

## 🎬 About This Episode

In this episode, we fix two major production issues in our Django Rick Roll generator:

1. **Duplicate Title Crash:** Two users submitting the same title will crash the app. We fix this with a custom `save()` method that generates a unique, readable URL code.
2. **Ugly Social Previews:** Skinny or tall images get cropped badly by social media. We fix this automatically using Pillow (PIL) to fit any image onto a 1200×630 canvas without stretching.

---

## Visual Explanation

*Here is the hand-drawn diagram explaining how the unique code system works:*

![Unique Code System Diagram](/Code%20visual.png)

*Replace `path/to/your/diagram.png` with the actual path to your tablet drawing (e.g., `assets/episode-4-diagram.png`).*

**How it works:**
Resizes the image to either match 630 in height, or 1200 in width. Then pastes the image in the middle of a dark canvas and saves it. 