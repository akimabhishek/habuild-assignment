# Habuild Product Growth Strategy: Community Traction & CTV Optimization

## Part 1: Presentation Slide Deck Structure

**Slide 1: Title Slide**
- **Title:** Revolutionizing Habit Building: AI-Driven Growth & CTV Engagement
- **Subtitle:** Strategic implementations for user retention, community traction, and advanced ML integrations at Habuild.

**Slide 2: Executive Summary**
- **Overview:** Transitioning Habuild from a broadcast-led yoga/fitness model to an interactive, AI-assisted personalized health journey, leveraging real session dynamics like "music and movement", daily micro-habits, and WhatsApp pledges (e.g., typing '10' or '11').
- **Goal:** Maximize user retention, increase Connected TV (CTV) casting for immersive experiences, and leverage modern machine learning for predictive drop-off mitigation and posture correction.
- **Key Pillars:** AI Call-bots, Computer Vision for Posture, Predictive Modeling, and WA-driven Cohort Activation.

**Slide 3: Key Observations from Recent Sessions**
- **Engagement Trends:** Users show initial enthusiasm in activities like "laughter yoga" or "10 minutes of music and movement", but lack personalized physical feedback.
- **Platform Usage:** High open rates on WhatsApp. The daily habit of typing a number (like '11' for back pain videos, or '10' for habits to look younger) acts as a strong micro-commitment. 
- **The "Confusion of the Screen":** Many users struggle with small mobile screens instead of casting to CTV. When the instructor turns to show a side view of a pose, users constantly break posture to look at their tiny screens.

**Slide 4: Core Challenges**
- **Form & Posture:** Lack of individual instructor feedback in scaled live/recorded sessions for poses like Bhujangasan (Cobra pose) or Shalabhasan.
- **Screen Limitations:** Mobile viewing reduces the immersive quality of yoga sessions. "Confusion of the screen" interrupts the flow.
- **Churn & Drop-offs:** Reactive rather than proactive retention strategies; users drop off silently when they lose motivation.

**Slide 5: Proposed Solution - The AI-Driven Feedback Loop**
- Integration of Computer Vision during live/recorded workouts to provide real-time form correction.
- Automated, hyper-personalized WhatsApp follow-ups offering rewards like the "back pain exercises" video.
- Proactive engagement via AI Call-bots to check in on missing users.
- Strategic nudges to shift users from mobile viewing to CTV.

**Slide 6: Boosting CTV & Community Traction**
- **CTV Nudges:** Target WA-engaged users (e.g., those who respond '10' or '11') with gamified incentives to cast to their Smart TVs. Let them know casting helps avoid the "confusion of the screen."
- **Community:** Build micro-communities based on WA participation, shared goals, and laughter yoga cohorts.
- **Impact:** Larger screen real estate drives deeper immersion, increasing session completion rates and habit stickiness.

**Slide 7: Modern AI/ML Implementations**
- **Vision:** Runtime computer vision posture correction for key poses.
- **Generative AI:** Synthetic, personalized video generation for individual mistake correction (e.g., sending a customized video tip on WhatsApp).
- **Predictive ML:** Churn and conversion scoring based on multi-touchpoint data (WA opens, session length, daily pledges).

**Slide 8: Expected Impact & ROI**
- **Retention:** Expected 25% increase in Day-30 retention through proactive AI check-ins.
- **Monetization:** Higher conversion from trial to paid due to personalized AI form correction.
- **Engagement:** 40% increase in CTV casting driven by targeted WA cohorts.

---

## Part 2: Product Demo Script: AI Call-Bot Check-in System

**Objective:** A conversational AI call-bot that reaches out to users who have missed 2 consecutive sessions, checking on their well-being and seamlessly modifying their schedule to prevent complete churn.

**Scenario:** User (Rahul) has missed his morning yoga sessions for the last two days. The AI Call-Bot (Aisha) initiates a voice call.

**[Phone Rings]**
**Rahul:** Hello?
**Aisha (AI Bot):** Hi Rahul, this is Aisha from Habuild! I noticed you couldn't make it to our morning music, movement, and laughter yoga sessions for the last two days. Just calling to check in—is everything okay? 
**Rahul:** Oh, hi. Yeah, I've had some early morning meetings this week, so I couldn't join.
**Aisha:** I completely understand, work can get in the way! Do you remember our micro-habit pledge from yesterday? You typed '11' on WhatsApp to promise you'd attend! Would you like me to temporarily shift your session reminders to our 6 PM evening batch for the rest of the week so you can keep that promise?
**Rahul:** That would actually be great. I can do 6 PM.
**Aisha:** Perfect! I've updated your schedule. You'll get your WhatsApp reminder at 5:45 PM today. Remember, even 10 minutes of movement makes a huge difference. See you in the evening, Rahul!
**Rahul:** Thanks, Aisha. See you.

---

## Part 3: Modern AI/ML Implementations

### 1. Cohort Identification for CTV
- **Concept:** Identify cohorts of users who open WA messages and play quizzes (or type responses like '10' or '11' for bonus videos) to increase CTV.
- **Implementation:** Utilize a clustering algorithm on event data to segment these highly engaged mobile users. Deploy targeted WA campaigns (e.g., "Cast to your TV to avoid the 'confusion of the screen' during Surya Namaskar!") offering step-by-step casting instructions.
- **Goal:** Shift consumption to CTV to enhance immersion and session completion rates, significantly increasing LTV (Life-Time Value).

### 2. Runtime Computer Vision Posture Correction
- **Concept:** A feature for live/recorded sessions where users enable video for runtime computer vision posture correction and WA feedback.
- **Implementation:** Run a lightweight edge-AI pose-estimation model (like MediaPipe) directly in the browser or app. The model maps key skeletal points in real-time. If a user’s alignment is off (e.g., knees bending during Shalabhasan, or stomach pushed out in Setubandhasan), the system logs the error.
- **Feedback Loop:** Post-session (or via non-intrusive runtime UI), the user receives automated feedback on WhatsApp: *"Great session today! We noticed your knees were bending during Shalabhasan. Remember to keep your knees straight and toes pointing out!"*

### 3. AI-Generated Personalized Videos
- **Concept:** AI-generated personalized videos sent individually to strengthen mistake areas.
- **Implementation:** Using Generative AI video synthesis (e.g., a digital avatar of the Habuild lead instructor), the system takes the logged CV posture errors and generates a 10-15 second personalized video. 
- **Delivery:** *"Hi Rahul, I noticed you were struggling to keep your spine straight during Bhujangasan today. Watch this quick 10-second clip on how to increase the distance between your ear and shoulder for a better stretch."* This creates a high-touch, VIP coaching experience at a massive scale.

### 4. Predictive Machine Learning Modeling
- **Concept:** Predictive machine learning modeling for user drop-off and conversion.
- **Implementation:** Train an XGBoost or Random Forest predictive model using features like:
  - WA message read latency and response to daily pledges (e.g., typing '11')
  - Quiz participation frequency
  - Ratio of CTV vs. Mobile viewing
  - Session completion percentages
- **Action:** The model outputs a daily 'Churn Risk Score' and 'Conversion Readiness Score' for every user. High-risk users automatically trigger the AI Call-Bot, while high-conversion users receive premium subscription upgrade offers on WhatsApp.
