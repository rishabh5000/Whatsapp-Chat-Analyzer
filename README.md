# WhatsApp Chat Analyzer

## Overview
The **WhatsApp Chat Analyzer** is a web-based application that allows users to upload a `.txt` file containing chat history from WhatsApp groups. Users can choose to analyze the overall group activity or focus on a particular member. The application provides various insights through statistical analysis and visualizations.

## Features
- Upload `.txt` file of WhatsApp chat exports.
- Select analysis type:
  - **Overall Group Analysis**: Get insights about the entire group.
  - **Individual Member Analysis**: Focus on a specific participant.
- Various chat statistics and insights:
  - Total messages sent
  - Total Media and Links sent
  - Most active participants
  - Word frequency analysis
  - Montly and Daily Timeline
  - Activity Map
  - Emoji Analysis
- Data visualizations using **Matplotlib** and **Seaborn**.
- User-friendly interface using **Streamlit**.

## Tech Stack
- **Python** (Backend processing)
- **Pandas, NumPy** (Data Preprocessing)
- **Matplotlib, Seaborn** (Data Visualization)
- **Streamlit** (User Interface)

## Installation
### Prerequisites
Ensure you have Python installed (version 3.x recommended).

### Steps
1. Clone the repository:
   ```bash
   git clone https://github.com/Shrut2112/WhatsappChatAnalyzer.git
   ```
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```

## Usage
1. Open the application in your web browser.
2. Upload a WhatsApp chat `.txt` file.
3. Select whether to analyze the **entire group** or a **specific member**.
4. View various statistics and visualizations.

## Example Analysis
- Most active members in a group.
- Most used words and emojis.
- Daily and Weekly messaging trends.

## License
This project is licensed under the MIT License.

