# 3-meta-prompt

_Model: qwen2.5:1.5b (local, via Ollama), temperature 0.3_

## Turn 1: prompt

```text
I want to write a prompt that helps me plan a weekly study schedule for learning cloud engineering. Before writing it, ask me up to 5 clarifying questions. Ask the questions only, no prompt yet.
```

## Turn 1: response (6s)

1. What specific skills or concepts in cloud engineering are you most interested in mastering this week?
  2. Do you have any particular areas where you feel you need more practice or understanding?
  3. Are there any upcoming projects or assignments that you plan to work on this week that you would like to include in your study schedule?
  4. How much time do you typically allocate to studying each day, and are there any days where you might need more or less time?
  5. Do you have any specific resources or tools you would like to use to help you study this week?

## Turn 2: prompt

```text
Answers: 1) about 8 hours per week, 2) evenings on weekdays and Saturday morning, 3) goal: pass AWS Cloud Practitioner in 8 weeks, 4) I learn best with hands-on labs, 5) I have no AWS spend budget, so use free-tier or local mocks.
Now write the final, structured prompt I should use (Goal, Context, Output, Boundaries).
```

## Turn 2: response (14s)

**Prompt:**

**Goal:** Master AWS Cloud Practitioner certification within 8 weeks.

**Context:** You are a cloud engineer aiming to pass the AWS Cloud Practitioner certification within 8 weeks. You have a flexible schedule and are committed to learning hands-on through practical exercises and simulations.

**Output:** A detailed weekly study schedule that includes a mix of theoretical learning, hands-on practice, and review sessions.

**Boundaries:** The schedule should be realistic, achievable within 8 weeks, and should be adjusted based on your progress and availability. The schedule should be structured to ensure a balance between theoretical learning and practical application.

---

**Example Response:**

**Goal:** Master AWS Cloud Practitioner certification within 8 weeks.

**Context:** You are a cloud engineer aiming to pass the AWS Cloud Practitioner certification within 8 weeks. You have a flexible schedule and are committed to learning hands-on through practical exercises and simulations.

**Output:** A detailed weekly study schedule that includes a mix of theoretical learning, hands-on practice, and review sessions.

**Boundaries:** The schedule should be realistic, achievable within 8 weeks, and should be adjusted based on your progress and availability. The schedule should be structured to ensure a balance between theoretical learning and practical application.

---

Feel free to adjust the details based on your specific needs and preferences!
