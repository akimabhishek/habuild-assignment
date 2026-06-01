import collections
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# Create presentation
prs = Presentation()

# Slide 1: Title Slide
slide_layout = prs.slide_layouts[0] # Title slide layout
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
subtitle = slide.placeholders[1]

title.text = "Revolutionizing Habit Building: AI-Driven Growth & CTV Engagement"
subtitle.text = "Strategic implementations for user retention, community traction, and advanced ML integrations at Habuild."

# Slide 2: Executive Summary
slide_layout = prs.slide_layouts[1] # Title and Content layout
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Executive Summary"
body_shape = slide.placeholders[1]
tf = body_shape.text_frame

p = tf.add_paragraph()
p.text = "Overview: Transitioning Habuild from a broadcast-led yoga model to an interactive, AI-assisted personalized health journey."
p.level = 0

p = tf.add_paragraph()
p.text = "Goal: Maximize user retention, increase Connected TV (CTV) casting, and leverage modern machine learning for predictive drop-off mitigation."
p.level = 0

p = tf.add_paragraph()
p.text = "Key Pillars: AI Call-bots, Computer Vision for Posture, Predictive Modeling, and WA-driven Cohort Activation."
p.level = 0

# Slide 3: Key Observations from Recent Sessions
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Key Observations from Recent Sessions"
tf = slide.placeholders[1].text_frame

p = tf.add_paragraph()
p.text = "Engagement Trends: Initial enthusiasm in 'laughter yoga', but lacks personalized physical feedback."
p.level = 0

p = tf.add_paragraph()
p.text = "Platform Usage: High open rates on WhatsApp. Typing daily pledges acts as a strong micro-commitment."
p.level = 0

p = tf.add_paragraph()
p.text = "The 'Confusion of the Screen': Users struggle with small mobile screens instead of casting to CTV. Breaking posture to look at screens is common."
p.level = 0

# Slide 4: Core Challenges
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Core Challenges"
tf = slide.placeholders[1].text_frame

p = tf.add_paragraph()
p.text = "Form & Posture: Lack of individual instructor feedback in scaled live/recorded sessions."
p.level = 0

p = tf.add_paragraph()
p.text = "Screen Limitations: Mobile viewing reduces the immersive quality of yoga sessions."
p.level = 0

p = tf.add_paragraph()
p.text = "Churn & Drop-offs: Reactive rather than proactive retention strategies; users drop off silently."
p.level = 0

# Slide 5: Proposed Solution - The AI-Driven Feedback Loop
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Proposed Solution: AI-Driven Feedback Loop"
tf = slide.placeholders[1].text_frame

p = tf.add_paragraph()
p.text = "Integration of Computer Vision during workouts to provide real-time form correction."
p.level = 0

p = tf.add_paragraph()
p.text = "Automated, hyper-personalized WhatsApp follow-ups offering rewards."
p.level = 0

p = tf.add_paragraph()
p.text = "Proactive engagement via AI Call-bots to check in on missing users."
p.level = 0

p = tf.add_paragraph()
p.text = "Strategic nudges to shift users from mobile viewing to CTV."
p.level = 0

# Slide 6: Boosting CTV & Community Traction
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Boosting CTV & Community Traction"
tf = slide.placeholders[1].text_frame

p = tf.add_paragraph()
p.text = "CTV Nudges: Target WA-engaged users with gamified incentives to cast to their Smart TVs."
p.level = 0

p = tf.add_paragraph()
p.text = "Community: Build micro-communities based on WA participation and shared goals."
p.level = 0

p = tf.add_paragraph()
p.text = "Impact: Larger screen real estate drives deeper immersion, increasing session completion rates and habit stickiness."
p.level = 0

# Slide 7: Modern AI/ML Implementations
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Modern AI/ML Implementations"
tf = slide.placeholders[1].text_frame

p = tf.add_paragraph()
p.text = "Vision: Runtime computer vision posture correction for key poses."
p.level = 0

p = tf.add_paragraph()
p.text = "Generative AI: Synthetic, personalized video generation for individual mistake correction via WhatsApp."
p.level = 0

p = tf.add_paragraph()
p.text = "Predictive ML: Churn and conversion scoring based on multi-touchpoint data (WA opens, session length)."
p.level = 0

# Slide 8: Expected Impact & ROI
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "Expected Impact & ROI"
tf = slide.placeholders[1].text_frame

p = tf.add_paragraph()
p.text = "Retention: Expected 25% increase in Day-30 retention through proactive AI check-ins."
p.level = 0

p = tf.add_paragraph()
p.text = "Monetization: Higher conversion from trial to paid due to personalized AI form correction."
p.level = 0

p = tf.add_paragraph()
p.text = "Engagement: 40% increase in CTV casting driven by targeted WA cohorts."
p.level = 0

# Save presentation
prs.save('Habuild_Strategy.pptx')
print("Successfully generated Habuild_Strategy.pptx")
