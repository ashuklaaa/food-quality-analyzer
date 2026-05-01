# FreshSense | Smart Food Quality Analyzer

This is an end-to-end intelligent produce monitoring system built with Next.js, IoT sensor logic, and Machine Learning (Genkit).

## Project Overview
The application evaluates food freshness using data from **MQ135 (Gas)** and **DHT11 (Temp/Humidity)** sensors. It calculates a weighted freshness score (0-100) and predicts the remaining shelf life.

### Tech Stack
- **Framework**: Next.js 15 (App Router)
- **Styling**: Tailwind CSS & ShadCN UI
- **AI/ML**: Genkit (Google Gemini)
- **Icons**: Lucide React

## How to open and run in VS Code

If you want to run this project on your own computer using VS Code, follow these steps:

1. **Prerequisites**: Ensure you have [Node.js](https://nodejs.org/) (v18 or later) installed.
2. **Setup**:
   - Download the project files to a folder on your computer.
   - Open VS Code and select **File > Open Folder...**, then choose the project folder.
3. **Install Dependencies**:
   - Open the integrated terminal in VS Code (`Ctrl+`` or `Cmd+``).
   - Run the following command:
     ```bash
     npm install
     ```
4. **Environment Variables**:
   - Create a `.env` file in the root directory.
   - Add your Google Generative AI API Key:
     ```env
     GOOGLE_GENAI_API_KEY=your_api_key_here
     ```
5. **Run the Development Server**:
   - In the terminal, run:
     ```bash
     npm run dev
     ```
   - Open [http://localhost:9002](http://localhost:9002) in your browser to view the app.

## Project Structure
- `src/app/page.tsx`: The Home page.
- `src/app/data/page.tsx`: The Real-time Dashboard.
- `src/app/iot/page.tsx`: Hardware and IoT setup details.
- `src/ai/flows/`: Machine Learning logic for freshness scoring.

---
*Note: The web pages are written in `.tsx` (React/TypeScript) files. These files are processed by Next.js to generate the HTML you see in the browser.*
