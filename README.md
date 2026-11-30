
### Regression Analysis & Plot

<img width="818" height="707" alt="截圖 2026-09-22 晚上11 09 53" src="https://github.com/user-attachments/assets/7a073cbd-bdb1-4e6b-8fda-1c92a5753c01" />

#### Parameter Interpretation:
* **Intercept ($a = 207.1\text{ ms}$):** Represents the baseline cognitive preparation time and raw clicking latency before physical cursor movement begins under a high-pressure booking scenario.
* **Slope ($b = 137.2\text{ ms/bit}$):** Represents the inverse of human motor processing rate. For every $1\text{ bit}$ increase in index of difficulty ($ID$), movement time increases by approximately $137.2\text{ ms}$.
* **Analysis:** **Step 2 (Select Seat)** presented the highest difficulty ($\text{Mean ID} = 4.35\text{ bits}$) and longest movement time ($\text{Mean MT} = 806\text{ ms}$), accounting for the only selection error ($1.8\%$). This aligns with Fitts' Law predictions,indicating that smaller/densely packed targets in seat selection require higher motor precision and visual verification.

---

## 8. Getting Started

Clone the repository and open `index.html` in a modern web browser. No backend server is required.

[https://github.com/cheeen712/11-25.git](https://github.com/cheeen712/11-25.git)

Then open:

```text
index.html
```

---

## 9. Demo

* **Live Demo:** [Demo網頁連結](https://cheeen712.github.io/11-25/)

* **Video:** [Demo影片](https://youtu.be/OCyX2UmX304)
(點擊下方圖片即可觀看) [![Fitts' Law Experiment Demo](https://img.youtube.com/vi/OCyX2UmX304/maxresdefault.jpg)](https://youtu.be/OCyX2UmX304)
