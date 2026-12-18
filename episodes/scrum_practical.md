---
title: "Scrum Practical"
teaching: 60
exercises: 100
---


:::::::::::::::::::::::::::::::::::::: questions 

- How to prepare for Sprint Planning meetings?
- How to conduct Sprint Planning meetings?
- How is the Sprint Backlog created?
- How do Developers select, manage, and progress User Stories during a Sprint?
- How can teams improve collaboration using agreed ways of working?
- How do we conduct Sprint Review meetings?
- What does this meeting achieve?
- How do we conduct Sprint Retrospective meetings?
- What does this meeting achieve for the team and the Scrum process?  
- How can previous retrospective actions and Sprint [Velocity](../learners/reference.md#velocity) inform future sprints?
- How do we refine the backlog?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

By the end of this chapter, you will be able to:

- Understand the purpose and structure of a Sprint Planning meeting in [Scrum](../learners/reference.md#scrum).
- Understand and define clear [Definition of Done](../learners/reference.md#definition-of-done) (DoD).
- Define a clear and achievable [Sprint Goal](../learners/reference.md#sprint-goal) using the SMART criteria.
- Identify candidate backlog items that align with the Sprint Goal.
- Estimate [Story Points](../learners/reference.md#story-points) for each user story using Planning Poker.
- Validate the Sprint Goal and sprint scope based on effort estimates.
- Create a [Sprint Backlog](../learners/reference.md#sprint-backlog) and commit to the sprint, including Stroies and priorities.
- Collaborate effectively as a [Scrum Team](../learners/reference.md#scrum-team) to plan and commit to a realistic sprint.
- Understand how Sprint Development work is organised and managed using the Sprint Backlog and Kanban board.
- Learn how to manage blocked work effectively.
- Explore collaborative ways of working and apply improvements from the Sprint Retrospective.
- Use Sprint Review meetings to demonstrate the Sprint [Increment](../learners/reference.md#increment) to the [Stakeholders](../learners/reference.md#stakeholder).
- Evaluate the [Sprint Goal](../learners/reference.md#sprint-goal) progress and alignment with the Product Vision.
- Celebrate achievements and identify improvements.
- Demonstrate how positive and negative retrospective feedback can be used to improve the Scrum process.
- Learn how to review previous action items and create actionable plans for continuous improvement.  
- Be able to add new user stories, based on changes in requirements and priorities from the [Product Owner](../learners/reference.md#product-owner) and [Stakeholders](../learners/reference.md#stakeholder).

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor

## INSTRUCTOR NOTE: BEFORE YOU BEGIN

- Please do not read the notes line by line or display all of the text during the course, as this may overwhelm participants.
Prepare thoroughly in advance and use the diagrams to explain concepts visually and guide discussion.
- Keep each challenge time boxed; remember too that the timings stated are only a guide. It is likely that the learners will take longer in this chapter in the first sprint, but less time in subsequent sprints as they become accustomed to the course material.

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

This paragraph will be an introduction to the scrum practical.

The following sections are all currently taken from the relevant chapters regarding scrum ceremonies (Planning, Development, Review, Retro, Backlog Refinement) in the Agile Fundamentals course. Obviously they need reviewing and the format probably requires some consideration as well - there's definitely too much information on this single page now.

# 4 Sprint Planning

## 4.1. Introduction

The Kanban practical gave us a ready-made [Product Backlog](../learners/reference.md#product-backlog).

Now, it’s time to move forward. In this next chapter, you’ll learn how to take that refined Product Backlog and plan your Sprint. In Scrum, a sprint is a short, time-boxed period during which the Scrum Team works to complete a set of [product backlog items](../learners/reference.md#product-backlog-item-pbi). Sprints typically last two to four weeks. 

Sprint planning is a Scrum event held at the beginning of a sprint to set expectations for upcoming work. The team collaborates to define sprint goals, determine what work can be accomplished within the sprint, and outline the steps for completing the necessary tasks. 

The key participants of the Sprint planning meetings are the P.O., the [Development Team](../learners/reference.md#development-team) and the Scrum Master. 

- The P.O. defines the sprint goal (we will cover it in detail in the [section below](../episodes/sprint_practical.md#define-the-sprint-goal)) based on the value that they seek and what backlog items contribute to that goal.
- The Development Team needs to understand how they can or can't deliver that goal.
- The Scrum Master chairs the meeting, ensuring that the planning process is followed and that everybody participates and understands.

Sprint planning should be constrained to no more than two hours for each week of the sprint. So, for example, the sprint planning meeting for a two-week sprint would be no longer than four hours.


Here is a reminder of the slide that visualises the [Sprint Planning](../learners/reference.md#sprint-planning) meeting. 
![The Sprint Planning meeting](./fig/sprint_planning_from_slide.png){alt='Sprint Planning visualisation from slides'} [Image Source: Agile Methods for RSE](../episodes/references_external.md)

::::::::::::::::::::::::::::::::::::: callout

The **input** to the Sprint Planning is the refined Product Backlog. 

The **outcome** of the Sprint Planning is a Sprint Backlog, created after the team agrees on a clear Sprint Goal and understands how they will work toward it.

:::::::::::::::::::::::::::::::::::::


## **4.2. Prepare for the Sprint Planning Meeting**

> **Note:** _If you are about to plan your **first sprint**, you can skip Section 4.2 and head straight to Section 4.3._

Before you jump into Sprint Planning, take a moment to remember the lessons from your last sprint. The improvements your team identified during the [Sprint Retrospective](../learners/reference.md#sprint-retrospective) Meeting should guide how you plan and work in the new sprint. This helps you avoid repeating old mistakes and encourages continuous improvement.


::::::::::::::::::::::::::::::::::::: challenge 

## **Challenge 1: Review Retrospective Actions (1 minute)**

1. Look at your _Retrospective Wall_ created at the end of the last sprint.
2. Review the action plan so you remember what the team agreed to start, stop, and continue doing.
3. Keep these actions in mind throughout the upcoming sprint and actively work on them as a team.
4. **Scrum Master:** It is your responsibility to remind the team of these commitments and help ensure improvements to team dynamics, processes, and tools are followed through.

:::::::::::::::::::::::::::::::::::::


## 4.3. Conduct the Sprint Planning Meeting 


In this section, we will take a closer look at the Sprint Planning process, how a Scrum team collaborates to plan a sprint, define what work will be done, and determine how it will be accomplished.

The main steps in the sprint planning meeting are:

1.	Define the Sprint Goal
2.	Identify candidate backlog items
3.	Estimate Effort / Story Points
4.	Create the Sprint Backlog & Commit for the Next Sprint
   
We will explore each of these activities in detail below, with hands-on exercises to practice and understand them. You will also see examples using the same "Rental Booking" product featured in [Chapter 3](../episodes/requirements.md#defining-the-product) for demonstration purposes.

::::::::::::::::::::::::::::::::::::: callout

**It is worth noting that:**

- Steps 2, 3, and 4 in the Sprint Planning Process are iterative: after estimating effort, the team may need to adjust which backlog items are included.
- Sometimes iteration may loop back to Step 1 (Define the Sprint Goal) if major adjustments affect what can realistically be achieved.
- During the Sprint Planning session, the Sprint Goal is not fixed; it should be validated and updated if necessary, before the sprint begins.

::::::::::::::::::::::::::::::::::::: 

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor

## Instrutors Guide: Section Planning Across Sprints

The entire DoD section 4.3.0., along with the associated Challenge 2, only needs to be addressed in Sprint 1. For the rest of the Sprints it would be covered in Sprint Retrospective Chapter.

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

Before we can decide what to plan for the sprint, there is one critical question the team must align on:

**How will we know when work is truly finished?**

Without a shared understanding of what “done” means, teams risk planning work that cannot realistically be completed within the sprint, underestimating effort, or disagreeing later on whether a user story is complete. This often leads to unfinished work, rework, and frustration during the [Sprint Review](../learners/reference.md#sprint-review).

To avoid this, Scrum teams establish a shared agreement called the Definition of Done (DoD) before committing to sprint work.

### 4.3.0.	Definition of Done (DoD)

- The Definition of Done includes all of the characteristics and standards an [Increment](../learners/reference.md#increment) needs to meet in order to be released.
- The DoD should be inspected and adapted at the [Sprint Retrospective](../learners/reference.md#sprint-retrospective). 

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor
What are some best practices for creating a definition of done?

- **Define the criteria with your team:** Defining the DoD should be a collaborative effort that involves the whole team, including developers, testers, product owners, and relevant stakeholders. Creating a DoD ensures a shared understanding of what it means for a product increment to be complete.
- **Keep it visible:** The DoD should be available and visible during sprint planning or when there are discussions around estimating product backlog items. The team should be able to refer to it regularly. Print it out and hang it on the wall, or include it in a wiki or the project plan. 
- **Be practical and realistic:** The DoD should be achievable within the time frame and with available resources. More importantly, it should be relevant to what customers actually need.
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

**How do you start the Definition of Done?**

The DoD starts with organisational standards that all teams must follow as a minimum. That infers that teams can add to the organisational DoD but cannot omit items from it. If multiple teams work on one product, they comply with the same DoD, but each team might have additional items in their DoD.

![Example DoD based on an example provided by Don McGreal](./fig/example-of-DoD.png){alt='Example DoD based on an example provided by Don McGreal.'} [Image Source: Scrum.org](https://www.scrum.org/resources/blog/definition-done-dod-explanation-and-example?utm_source=google&utm_medium=adwords&utm_id=psmii&adgroup=%7Bgroupid%7D&gad_source=1&gad_campaignid=21115698175&gbraid=0AAAAADyZLu90vL1ONemLwivzQyV9CRq5r&gclid=CjwKCAjwnN3OBhA8EiwAfpTYeoLgyPC2m-p_l54jaTvfmcumtE2f15zuaqFMBV8jxeon8aulaWinZxoCWUAQAvD_BwE)

**Difference between DoD and Acceptance Criteria (AC)**

- The DoD is a set of high-level criteria for determining if a product increment is complete. It applies to all product increments and defines the overall quality of a product. 
- In contrast, acceptance criteria are low-level conditions that apply only to specific user stories or features. AC defines whether a user story is acceptable to a customer.
- Acceptance criteria are assigned to each [Product Backlog Item (PBI)](../learners/reference.md#product-backlog-item-pbi).
- **An example of DoD could be:** “All documentation is written and updated.”
- **An example of AC could be:** “The link to the user documentation is accessible from the navigation menu.”  

![The relationship between DoD and AC](./fig/DoD.png){alt='The relationship between DoD and AC'} [Image Source: Scrum.org](https://www.scrum.org/resources/blog/definition-done-dod-explanation-and-example?utm_source=google&utm_medium=adwords&utm_id=psmii&adgroup=%7Bgroupid%7D&gad_source=1&gad_campaignid=21115698175&gbraid=0AAAAADyZLu90vL1ONemLwivzQyV9CRq5r&gclid=CjwKCAjwnN3OBhA8EiwAfpTYeoLgyPC2m-p_l54jaTvfmcumtE2f15zuaqFMBV8jxeon8aulaWinZxoCWUAQAvD_BwE)

> **Note:** For further details on DoD you can watch this [Video](https://www.scrum.org/resources/crafting-definition-done)

::::::::::::::::::::::::::::::::::::: challenge
## Challenge 2: Create Your Team’s Definition of Done (5 minutes)

> **Note:** This Challenge only needs to be done in Sprint 1. For the rest of Sprints teams will be inspecting and adapting their DoD during the [Sprint Retrospective](../learners/reference.md#sprint-retrospective). 

1. As a team, think about everything that must be completed for a product increment to be usable and valuable.
Write each activity or condition on a separate sticky note and place them on the board.
2. Group similar or duplicate items together.
3. Discuss and clarify any items that are unclear or ambiguous.
   - Ask: Is this required for every user story to be considered done?
4. Agree as a team on which items should be included in your Definition of Done.
   - Remove items that describe how work is done (tasks) rather than when it is done.
   - (Don't throw these items away! They might be useful then defining Acceptance Criteria on upcoming tasks.)
5. Take a team vote to confirm that everyone agrees with the Definition of Done.

::::::::::::::::::::::::::::::::::::: 


### 4.3.1.	Define the Sprint Goal

During sprint planning, teams can easily get stuck discussing small details, like which task to do first, who should do it, and how long it will take.
That’s where the sprint goal helps.

A sprint goal explains the purpose of the sprint. It gives the team a shared objective and reminds everyone why the sprint is worth doing.

So far in this course, your goal has been to work toward a [Minimum Viable Product](../learners/reference.md#minimum-viable-product) (MVP) or first release. Remember that:

- You don’t have to finish all the MVP user stories in one sprint.
- A release can include multiple sprints, depending on how much work is needed.

Creating the sprint goal is the P.O.’s responsibility, but it should be done together with the whole Scrum Team, including the Development Team, Scrum Master, and Product Owner.

The concept of SMART plays an important role in setting sprint goals. SMART stands for

- Specific
- Measurable
- Achievable
- Relevant
- Time-bound

Following SMART ensures that you set attainable goals that provide measurable results and contribute to your larger organizational objectives.

**You can see examples of sprint goals for the 'Rental Booking' product in the image below:**

![Examples of Sprint Goals for Rental Booking product](./fig/USM-Just-Sprint-Goals.png){alt='Examples of Sprint Goals for Rental Booking product'}

### 4.3.2.	Identify Candidate Backlog Items

Once the Sprint Goal is clear, the next step is to identify the user stories that will help achieve it. The P.O. presents the high-priority items from the product backlog, and the team discusses which ones best support the Sprint Goal. 

**Examples of candidate backlog items for the Sprint Goals defined for the 'Rental Booking' product are shown in the image below:**

![Candidate Backlog Items Supporting Rental Booking Sprint Goals](./fig/USM-Sprint-Goal-Identified-UserStories.png){alt='Candidate Backlog Items Supporting Rental Booking Sprint Goals'}

::::::::::::::::::::::::::::::::::::: challenge 

## Challenge 3: Define the Sprint Goal & Identify Candidate Backlog Items (5 minutes)

As a team, work with your P.O. to define a clear Sprint Goal.

**Decide:**

- What specific capability or outcome should be delivered by the end of this sprint?
- How will we measure whether the Sprint Goal has been achieved?
- Is the goal realistic given the sprint duration?

**Identify Candidate Backlog Items:**

- Review the product backlog and identify the user stories that will contribute to achieving the Sprint Goal.
- Discuss and agree on a shared Sprint Goal that everyone understands and supports.

**Further Instructions:**

- Scrum Masters: Ensure that all team members actively participate in the discussion.
- Make sure the Sprint Goal follows the SMART criteria described above in section 1.
- Online participants: Use the "sprint goal candidate" tag in the [Miro board](https://miro.com/app/board/uXjVGUAP40E=/) to mark the identified user stories.

::::::::::::::::::::::::::::::::::::

### 4.3.3.	Estimate Stories with relative Story Points
   
Sprint planning requires some level of [estimation](../learners/reference.md#estimation). A Story Point is a number that represents:

- **Volume:** How much there is
- **Complexity:** How difficult it is
- **Knowledge:** What we know
- **Uncertainty:** What’s not known

Story points are relative, and are not connected to any specific unit of measure.

Planning Poker is a game used to obtain a consensus on how long each User Story will take to complete. Each team member has a set of poker cards with a time estimation written on the back (e.g., ‘don’t know’, ‘infinity’, 0, ½, 1, 3, 5, 10, 13, 20, 50, 100’). In this scale, smaller numbers (e.g., 1) indicate that the story will take less effort, while larger numbers (e.g., 20 or 50) indicate that the story will take more effort.


:::::::::::::::::::::::::::::::::::: callout

A team can only make estimations based on what they have learnt so far. As more sprints are completed, the team's ability to predict and reach a consensus on how long tasks will take will improve.

::::::::::::::::::::::::::::::::::::



![A typical set of Planning Poker cards](fig/poker.jpg){alt='Planning Poker cards.'}

To play Planning Poker, the following steps are repeated for each User Story that could contribute towards the Sprint Goal:

1.	Each player estimates the relative effort required for the User Story and plays the respective card face-down, so nobody can see.
2.	When every player has played a card, they are all turned over simultaneously and the answers compared. Team members are invited to explain why they chose their estimates, particularly those with very different answers to the rest of the team.
3.	Steps 1 and 2 may be repeated until a consensus is reached amongst the whole team.
4.	The agreed estimate (in story points) is added to the User Story. 

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor

**When Consensus Cannot Be Reached**

If it is likely that a consensus is not going to be reached after a few rounds, then the User Story can be shelved as the uncertainty around it is just too high for it to be planned at that time. It is likely that a secondary task will need to be generated on the product backlog to explore options that may bring greater clarity to the estimate.

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: callout

**Important things about Story Points**

- Story points measure volume, complexity, knowledge, and uncertainty, not exact hours or days.
- Estimates are relative — compare all stories to the smallest story in the list, not to a fixed time.
- **Example:** If Story B is roughly twice as complex as Story A, it gets about twice the points.
- Story points help teams plan, address uncertainty or risk, and commit to achievable work, without bias or emotional attachment.
- Story points reward team members for solving problems based on multiple measurements, not simply time spent. 

::::::::::::::::::::::::::::::::::::: 


::::::::::::::::::::::::::::::::::::: challenge 

## Challenge 4: Estimate Stories with relative Story Points (10 minutes)

As a team, estimate the effort required for the selected candidate user stories in relation to your Sprint Goal from [Challenge 3](../episodes/sprint_practical.md#challenge-3-define-the-sprint-goal--identify-candidate-backlog-items-5-minutes) above.

**Decide**

- Evaluate each story for how much work there is (volume), how difficult it is (complexity), how familiar the team is with the work (knowledge), and what is unknown or risky (uncertainty).
- Use Planning Poker to estimate story points **relatively**, by comparing each story to the smallest or simplest story (ideally, start with a simpler story first so this measure can be approximated).
- Reach a team consensus on each story’s estimate.
- Estimates should assume that each story meets the agreed Definition of Done (DoD).

Follow the steps of the Planning Poker game outlined above (1–4).

**Further Instructions:**

- Online participants: Use the Planning Poker tool on the [Miro board](https://miro.com/app/board/uXjVGUAP40E=/) to do this (instructions for how to play are on the board itself).
- If a consensus cannot be reached after a few rounds, set the story aside and create a secondary task to clarify it later.
- **Scrum Masters:** Ensure all team members participate, explain their reasoning, identify any risks that could make the story complex, and work toward a collaborative decision after listening to everyone.

::::::::::::::::::::::::::::::::::::


::::::::::::::::::::::::::::::::::::: challenge 

## Challenge 5: Validate Sprint Goal & Sprint Scope (5 minutes)

As a team, review the Sprint Goal and the identified backlog items against the Sprint Goal in light of your effort estimates.

**Decide:**

- Based on your estimates, can all the identified items/User Stories realistically be completed within the sprint duration?
- Can all selected stories realistically meet the Definition of Done (DoD) within this sprint?
- If the sprint seems overloaded, discuss and negotiate with the P.O. to:
  - Remove or defer some backlog items
  - Adjust the Sprint Goal if necessary

**Further Instructions:**

- **Scrum Masters:** Facilitate the discussion to ensure everyone participates.
- Focus on achieving a realistic, committed plan rather than trying to fit everything in.

::::::::::::::::::::::::::::::::::::


### 4.3.4. Create Sprint Backlog & Commit for the Next Sprint

The Sprint Backlog is the set of user stories that the team commits to completing in the upcoming sprint and it includes:

- The user stories or product backlog items selected to achieve the Sprint Goal.
- The effort estimates and priorities agreed on by the team.

The process so far in defining the Sprint Goal, selecting candidate backlog items, estimating effort, and validating scope has laid the foundation for creating a realistic, actionable sprint backlog.

Referring back to the introductory presentation, we can see that we now have the information required to create the [Kanban](../learners/reference.md#kanban-workflow) style sprint backlog, as shown below:

![The Sprint Backlog Kanban Board](./fig/sprint_backlog_kanban.png){alt='Kanban Style Sprint Backlog visualisation from slides'} [Image Source: Agile Methods for RSE](../episodes/references_external.md)


::::::::::::::::::::::::::::::::::::: challenge 

## Challenge 6: Create the Sprint Backlog & Commit for the Next Sprint (5 minutes)

Now that the Sprint Goal is validated and effort estimates are known, it’s time to create your Kanban-style Sprint Backlog.

1.	On a whiteboard or Flip chart (physical or digital), create four columns: _To Do, In Progress, Blocked, Done_.
2.	Move all user stories and tasks that were selected to go into the Sprint Backlog, into the To Do column.
3.	As the sprint progresses (in the following episode), team members will move tasks from _To Do → In Progress → Done_ or _Blocked_ if required.
   
**Further Instructions:**

- Scrum Masters: Ensure all team members agree on the stories in the Sprint Backlog and understand each one.
- Online participants: Use the relevant Kanban board in the [Miro board](https://miro.com/app/board/uXjVGUAP40E=/) for the current Sprint; remember that (1) you can duplicate elements from the User Story Map into the Kanban board (but not vice versa), and (2) you need to sync any changes following the duplication manually between the Kanban board and the User Story Map.

::::::::::::::::::::::::::::::::::::


![The Sprint Backlog](./fig/sprint_backlog.png){alt='Sprint Backlog visualisation from slides'} [Image Source: Agile Methods for RSE](../episodes/references_external.md)


# 5 Sprint Development Work

## 5.1. Introduction
During the Sprint Development period, you will complete the work required to finish the [Sprint Backlog](../learners/reference.md#sprint-backlog) Stories selected for the current [Sprint](../learners/reference.md#sprint), in order to achieve the [Sprint Goal](../learners/reference.md#sprint-goal).

## 5.2. Selecting User Stories

During the Sprint, participants working in Development roles (this may also include the [Scrum Master](../learners/reference.md#scrum-master) and/or  [Product Owner](../learners/reference.md#product-owner) in this course) will select Stories from the Sprint Backlog to work on.

Once a Story is selected:

- The [Developer](../learners/reference.md#developer) must assign the Story to themselves.
- Move the Story from the “To Do” column to the “Doing” column on the Kanban board.


### 5.2.1. How many Stories can I put into "In Progress"?

In Agile, a WIP (Work-In-Progress) limit controls how many tasks can be worked on at the same time in each stage of the [workflow](../learners/reference.md#kanban-workflow). WIP limits help by:

- Reducing multitasking and [context switching](https://www.atlassian.com/work-management/project-management/context-switching) between tasks
- Highlighting bottlenecks where work is getting stuck
- Improving workflow, so tasks are completed faster

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor

## INSTRUCTOR NOTE: Just for your knowledge, not to be shared with participnats

WIP limits can be applied to individuals, teams, or even the entire organisation. They can be set for the whole “In Progress” area of a Kanban board, for specific columns, or for both.

![WIP examples](./fig/WIP-examples.png){alt='WIP examples.'}

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

In this course, your sprint backlog acts as a Kanban board with the following workflow (columns): To Do, Doing, Blocked, and Done.

::::::::::::::::::::::::::::::::::::: callout

## Note:

While this course uses a fixed [Kanban workflow](../learners/reference.md#kanban-workflow), real-world teams often adapt their Kanban boards to suit their own objectives.

::::::::::::::::::::::::::::::::::::: 

A good starting point for teams is to set the WIP limit equal to the number of people working. For example, if three people are working on the project, only three Stories should be in the "Doing" column at any time. A new Story can be moved into "Doing" only when there are fewer than three Stories already there.

Similarly for a single person working on a project, a good starting point is to allow only one Story in the "Doing" column by setting its WIP limit to 1. This helps maintain focus, efficiency, and adaptability.

> **Extra Reading:** If you are interested in learning more about WIP limits and related concepts, you can refer to [The Kanban Guide
for Scrum Teams](https://scrumorg-website-prod.s3.amazonaws.com/drupal/2021-01/01-2021%20Kanban%20Guide.pdf?nexus-file=https%3A%2F%2Fscrumorg-website-prod.s3.amazonaws.com%2Fdrupal%2F2021-01%2F01-2021%2520Kanban%2520Guide.pdf) after the course.

### 5.2.2. Handling Blocked Stories

If a Story becomes blocked because the assigned owner (of the Story) is waiting on something:

- Move the Story to the “Blocked” column on the Kanban board.
- This indicates that the Story is no longer being actively worked on.
- The developer then picks up another story from the "To Do" column and moves it to the "Doing" column on the Kanban board (note that this should not exceed the WIP limit).

**Good practice:**

- Add a comment explaining why the Story is blocked.
- Link any related Stories where relevant.


::::::::::::::::::::::::::::::::::::: challenge 
## Challenge 1: Select a Story to work on (10 minutes)

- As a Team set WIP limit for "Doing" column (one Story per Developer).
- Each participant working in the Developer role should select a Story they want to work on from the Sprint Backlog.
- Assign the Story to yourself by writing your name on it.
- Move the Story from the "To Do" column to the "Doing" column on the Kanban board (Keep in mind WIP limit for "Doing" column).
- When work is complete, move the Story from the "Doing" column to the "Done" column on the Kanban Board.

> **Important:** An item can only be marked as "Done" and moved to the "Done" column once it meets the team’s Definition of Done (DoD). Before moving it to "Done" column, ensure that all criteria in the DoD have been satisfied.

### Ways of Working

You may decide as a team how you want to work on the Stories, but your approach should encourage **team collaboration**.

A few options include:

- Team members working individually as developers on separate Stories.
- Dividing roles (for example: one designer, one or two developers/builders, one tester, etc.).
- Using an Agile [pair-programming](../learners/reference.md#pair-programming) approach, where:
  - One person does the programming (in this course, the building/development).
  - Another reviews it to ensure it meets the acceptance criteria.
  - (Reminder: You are not doing any programming in this course, but you can follow the approach in this course to improve collaboration.)


## Further Instructions

### Online Participants

- As you are using **Minecraft**, you can not start working on your Stories until all team members have gathered in the valley.
- Once everyone is together in the same place then you can start working on your Stories.
- If a team member is lost:
  - Brainstorm as a team and come up with a strategy to find them in the valley.

### Team Collaboration and Improvement

- Consider what you discovered during the [Sprint Retrospective](../learners/reference.md#sprint-retrospective) (if this is not your first Sprint).
- Reflect on team dynamics and any challenges identified.
- Implement the agreed improvements and new ways of working during this challenge to improve collaboration if required.

### Scrum Master Responsibilities

- Ensure the team agrees on how they will work before starting.
- Make sure every team member supports the chosen way of working.
- Monitor the time throughout the challenge to keep it time boxed.
- Ensure the team is working as agreed and following the instructions.

::::::::::::::::::::::::::::::::::::

# 6 Sprint Review

## 6.1. Introduction
In this episode, you will learn how to prepare for and conduct a [Sprint Review Meeting](../learners/reference.md#sprint-review).


## 6.2. Sprint Review Meeting

A sprint review meeting is a fundamental ceremony in Agile development, specifically within the Scrum framework. It marks the end of a sprint, during which the [development team](../learners/reference.md#development-team) delivers a potentially shippable increment of product functionality.

In a sprint review, the [Scrum Team](../learners/reference.md#scrum-team) and stakeholders gather to review and demonstrate the work completed during the sprint. This provides an opportunity to showcase the features developed, gather feedback, and ensure alignment with the product vision and requirements.

::::::::::::::::::::::::::::::::::::: callout

**Important:** Anyone can be the facilitator of the Sprint Review; they can be a member of the Scrum Team, one of the stakeholders, or someone not involved in the project at all. Often, the [Product Owner](../learners/reference.md#product-owner) (P.O.) facilitates the Sprint Review since they are the stakeholders' representatives for the Scrum Team during the Sprint and they are often best at speaking the customer’s language.

::::::::::::::::::::::::::::::::::::: 


![The Sprint Review meeting](./fig/sprint_review.png){alt='Sprint Review Meeting visualisation from slides'}[Image Source: Agile Methods for RSE](../episodes/references_external.md)


## 6.3. Conduct a Sprint Review Meeting

Before conducting a sprint review meeting, you need to plan the review in advance. For example, decide which items will be reviewed and discussed. 

::::::::::::::::::::::::::::::::::::: callout

**Remember:** only work that has met the "_[Definition of Done](../learners/reference.md#definition-of-done)_" can be included in the sprint review.

:::::::::::::::::::::::::::::::::::::


::::::::::::::::::::::::::::::::::::: challenge 

## Challenge 1: Prepare for a Sprint Review Meeting (4 minutes)

In your teams,

1. Review the [Sprint Backlog](../learners/reference.md#sprint-backlog)

   - Look at all stories or features completed during the sprint.
   - Identify which ones meet the "_Definition of Done_" and are ready for review.

2. Select Stories for the Review

   - Choose stories to showcase in the meeting.

3. Plan the Demo Sequence

   - Decide the order in which stories will be presented.
   - Assign team members to demonstrate each story.


::::::::::::::::::::::::::::::::::::


Now that you have planned your sprint review meeting, the next step is to understand the key activities involved. A typical sprint review includes:

1.	Demonstration of completed work
2.	Feedback collection
3.	Alignment with the product vision
4.	Celebration of achievements
5.	Identification of improvements

We will explore each of these steps in detail and guide you through practical exercises where necessary to experience the sprint review process firsthand.

### 6.3.1.	Demonstration of Completed Work 

The development team demonstrates the features completed during the sprint to key stakeholders, including the product owner, customers, and other relevant parties.

### 6.3.2.	Feedback Collection 

Stakeholders provide feedback on the demonstrated features, enabling the team to adjust and prioritise work effectively in subsequent sprints.

::::::::::::::::::::::::::::::::::::: challenge 

## Challenge 2: Demo & Feedback Collection (5 minutes)

**Note:** Entire team, you are in the Sprint Review Meeting now!

**Step 1:** Demonstrate Completed Work

- Present the increment built during the sprint.
- For each story in the sprint backlog:
  
  i. State the [sprint goal](../learners/reference.md#sprint-goal) it fulfils  
  ii. Demonstrate the designed features  
  iii. Refer to the existing acceptance criteria from the backlog to show how the story is done  

**Step 2:** Verify, Collect, and Process Feedback

- Stakeholders (Product Owner in this training) check whether the work presented for each story meets the story's acceptance criteria:
  
  - All criteria met → success confirmed  
  - Some criteria not met → note bugs  
  - New ideas or enhancements  

- The team records any bugs or enhancements on Post-its.  
- **Enhancements** are added directly to the [Product Backlog](../learners/reference.md#product-backlog) (User Story Map).  
- **Bugs are handled as follows:**
  
  - If the bug arises because the story did not meet its acceptance criteria, write it on the same Post-it if there is space, or use a new Post-it attached to the original story, labeled as “bug” and move the story back to the Product Backlog.  
  - If the story met its acceptance criteria, but a new bug is discovered, the story can still be marked as done. The bug should be added as a separate item in the Product Backlog for prioritisation during backlog refinement by the Product Owner.
 - See the example scenarios demonstrated in figures given below for both types of bugs.

::::::::::::::::::::::::::::::::::::: 

::::::::::::::::::::::::::::::::::::: callout

**Important:** Do not prioritise or plan work on bugs or enhancements in the sprint review; this happens during backlog refinement.

::::::::::::::::::::::::::::::::::::: 


![Bug due to User Story not fully meeting "Acceptance Criteria"](./fig/USM-Example-Complete-unmet-acceptance-criteria-bug-example-scenario.png){alt='Bug due to User Story not fully meeting "Acceptance Criteria"'}

![Unexpected Bug, even after User Story Fully Meets "Acceptance Criteria"](./fig/USM-Example-Complete-new-bug-example-scenario.png){alt='Unexpected Bug even after User Story Fully Meets "Acceptance Criteria"'}

  
### 6.3.3. Revisit the Sprint Goal and Check the Alignment of the Completed Work With the Product Vision

During the Sprint Review, the Scrum Team and stakeholders take a close look at how much progress was made toward the sprint goal. They also check whether the work completed fits with the overall product vision. This helps make sure the team is on the right track and that what’s being built is moving the product in the right direction.

::::::::::::::::::::::::::::::::::::: challenge 
 
## Challenge 3: Evaluate the sprint goal progress and alignment with product vision. (3 minutes)

**Instructions:**

1. Review all completed stories in the sprint review.
2. Decide the overall sprint goal status:
  
   - **Fully achieved:** All stories related to the sprint goal are complete and meet their acceptance criteria.
   - **Partially achieved:** Some stories are complete, but one or more stories related to the sprint goal are incomplete or have unresolved bugs.
   - **Not achieved:** Most or all stories for the sprint goal are incomplete or fail to meet acceptance criteria.
     
3. Check if the completed work supports the product vision.
4. Note down any gaps for discussion related to product or process.

**Scrum Master:**
- Ensure product-related gaps are discussed in the Sprint Review meeting, as a part of this Challenge. Note that process-related gaps should be saved for the [Sprint Retrospective](../learners/reference.md#sprint-retrospective) meeting.

:::::::::::::::::::::::::::::::::::::


### 6.3.4. Celebration of Achievements

This provides an opportunity to celebrate the development team's accomplishments and acknowledge their hard work and dedication.

::::::::::::::::::::::::::::::::::::: challenge 
 
## CHALLENGE 4: Spotlight Moment (2 minutes)

Each team member, starting with the Scrum Master, should point out one thing another team member did that they found impressive, whether it’s a task, a contribution, or positive behaviour.

**Rules:**

1. You only appreciate someone else
2. Be specific. Here are some examples:

**Task-based recognition**

- “I appreciate how Alex designed the door hinge to reduce friction.”

**Behavior-based recognition (listening, empathy, collaboration, support)**
 
- “I appreciate how Adina checked in with teammates regularly to see if anyone needed support.”
- “I appreciate how Ann listened carefully to my concerns and asked thoughtful questions before suggesting a solution.”
- “I appreciate how David encouraged quieter team members to share their ideas in the meeting.”   

3. Avoid vague phrases like: **“Good job, Alex.”**
     
**Scrum Master:**

* Facilitates the appreciation round.
* Models the behavior by giving an example first.
* Ensures recognitions are specific and meaningful.
* Encourages visibility for silent or behind-the-scenes contributions.
* Helps the team practice consistent individual acknowledgment.

:::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: callout

**Missed a Recognition?**

If this is your first sprint and you didn’t spot someone to recognise, **don’t worry!** 

Pay attention during the upcoming sprint. Notice positive contributions, helpful behaviors, or tasks as they happen, so you can share your appreciation in the next Spotlight Moment 😊

:::::::::::::::::::::::::::::::::::::


### 6.3.5. Identification of Improvements

Through discussions and observations during the sprint review, areas for improvement in the development process can be identified and addressed in future iterations. These can then be shared in a future Sprint Retrospective.

In short, the sprint review promotes collaboration, [transparency](../learners/reference.md#transparency), and continuous improvement within the Agile development framework. It fosters a culture of open communication, collaborative working sessions, and shared responsibility for the product's success.

# 7 Sprint Retro

## 7.1. Introduction
In this episode, you will learn how to prepare for and conduct a [Sprint Retrospective Meeting](../learners/reference.md#sprint-retrospective), in order to improve the processes in future Sprints.


## 7.2. Sprint Retrospective Meeting

Sprint retrospectives are regular meetings that take place at the end of every sprint.

Their purpose is to help the team reflect, learn, and continuously improve.

**A retrospective aims to:**

- Evaluate how the previous sprint iteration or work item went — focusing on team dynamics, processes, tools, and their [Definition of Done](../learners/reference.md#definition-of-done) (DoD).
- Identify, articulate, and prioritise what went well and what didn’t.
- Create and implement a plan for improving the way the team works.

> **Important:** _Every team member should attend the retrospective, with a member of the team leading the discussion. This member can be the [scrum master](../learners/reference.md#scrum-master), [product owner](../learners/reference.md#product-owner), or it can rotate throughout the team._

**Benefits of sprint retrospectives**

1.	Achieve continuous improvement: Building an action plan and following up on it in future meetings is critical for growth.

2.	Improve team reflexivity: Reflexivity is the extent to which team members collectively reflect upon the team's objectives, strategies, and processes and adapt them to current or anticipated circumstances.



::::::::::::::::::::::::::::::::::::: callout

**Tips for Scrum Masters**

- Encourage the team to regularly review their capacity at the end of each sprint. Understanding how much work was realistically completed helps teams set achievable goals and forecast future progress.
- Introduce Sprint Velocity as a supportive metric. Sprint Velocity reflects the amount of work the team completed during the sprint and can help guide future sprint planning — not as a performance measure, but as a signal for improvement and predictability.
- When planning upcoming sprints, the team should consider the average velocity from previous sprints along with other factors such as holidays, technical challenges, or external dependencies.

  > **For example:** _If the team’s average velocity is 15 story points and there are no expected blockers, the team may commit to user stories totaling around 15 points for the next sprint._
  
- In the sprint retrospective meeting, use velocity trends to identify what supported or slowed the team’s progress. This can highlight systemic issues, process improvements, or opportunities for better collaboration.

:::::::::::::::::::::::::::::::::::::


::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor

# Instructor Notes: Practising Sprint Velocity Calculation

Ensure that participants practise calculating their sprint velocity in at least **one sprint**. Then encourage the team to think about velocity when creating the retro improvement list (during the retro meeting in Challenge 2).

- **After the first sprint:**  
  During the retrospective, the team can calculate sprint velocity by **summing the story points of all completed user stories**. The total represents the sprint velocity for that sprint.

- **For subsequent sprints:**  
  Sprint velocity should be calculated as the **average of all previous sprint velocities**.

**Ensure the following, as the team calculates velocity**

1. The team should create a list of all user stories that are fully completed.
2. These must be stories that have met all acceptance criteria and have been approved by both the Scrum Master and Product Owner.
3. Exclude partially completed stories: If a user story is only 90% complete, it should **not** be considered finished. Move it to the next sprint and re-evaluate the story points based on the remaining work.

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::


![The Sprint Retrospective meeting](./fig/sprint_retro.png){alt='Sprint Retrospective Meeting visualisation from slides'} [Image Source: Agile Methods for RSE](../episodes/references_external.md)



::::::::::::::::::::::::::::::::::::: challenge 

# Challenge 1: Review Previous Retrospective Actions (2 minutes)

**IMPORTANT:** Skip this challnege if you are in the first sprint. 

Before jumping into the retrospective meeting for the latest sprint, the Scrum Master should lead a short review of the action items agreed during the previous sprint retrospective.

**Step 1. Display the previous retrospective’s action list** (from the *“What changes can we make?”* column).

**Step 2. Review each action item briefly**, confirming:

   - Whether it has been completed  
   - Whether it is still in progress  
   - Whether it requires further discussion or new actions  

**Step 3. Celebrate completed actions** and acknowledge improvements achieved.

**Step 4. Highlight any actions that were not completed** and discuss whether they should:

   - Be carried forward  
   - Be re-defined  
   - Be dropped if no longer relevant  

**Step 5. Carry any outstanding items into the new retrospective** only if the team agrees they remain valuable.

::::::::::::::::::::::::::::::::::::: 


::::::::::::::::::::::::::::::::::::: challenge 

# Challenge 2: Conduct a Sprint Retrospective (6 minutes)

**Scrum Master: Facilitate the Session**

**Step 1. Set Up the Retrospective Wall**
   
Prepare a Retrospective Wall, clearly labelled with the sprint name and three columns:

- **What went well?**
- **What went wrong?**
- **What changes can we make?** (Actions)

> **Tip:** Don't forget to reflect on your Definition of Done (DoD). Did our DoD help us deliver a usable increment? If you learned something new, you can update the DoD during this Challenge.

> **Note:** Online participants: use the Sprint Retrospective Area on the [Miro board](https://miro.com/app/board/uXjVGUAP40E=/).
In-person teams: use the physical board/wall provided.


**Step 2. Gather Input from Team Members**
   
- Ask each team member to write their thoughts on Post-it notes (in person) or into an element on the retro board (online) in response to the first 2 questions above.  
- They should place each note under the appropriate column.


**Step 3. Cluster Similar Ideas**

- As a team, group similar notes together to create clear themes. (This helps focus the conversation and reduces duplication)


**Step 4. Vote on Key Issues (Under “What went wrong?”)**

- All participants vote on the notes in the **“What went wrong?”** column that they believe represent the biggest risks, blockers, or issues affecting team progress.  

**Step 5. Discuss the Top Issues**

Identify the **top two items** with the most votes and discuss each one, focusing on:

- Why it happened  
- How it affected the sprint  
- What the team can do differently next time  

> **Note:** Keep the discussion solution-focused and time-boxed.

**Step 6. Select Key Actions and Create an Action Plan**

- Agree on clear and achievable action items that address the top issues.  
- Add these to the **“What changes can we make?”** column and assign an owner for each.

> **Note:** If no owner is assigned, the _Scrum Master_ will take responsibility for ensuring the action is followed up.

**Further Guidance for Scrum Masters**

- Ensure every team member participates and has the opportunity to contribute.  
- Prevent any individual from dominating the conversation — all voices should be heard equally.  
- Manage time carefully for each activity and steer the discussion back on track if it begins to drift.  
- Encourage a psychologically safe environment where honest reflection is welcomed.
  
::::::::::::::::::::::::::::::::::::: 

::::::::::::::::::::::::::::::::::::: callout

**Review of Action Items**

- The Scrum Master will review the actions at the next Sprint Planning meeting to keep all action items visible during that session and to ensure they are addressed.
- These actions should also be reviewed at the start of the next retrospective meeting to confirm what has been completed and what still needs attention.  
- The Scrum Master is responsible for ensuring that priority items are progressed and ideally completed by the time the next retrospective is held.

::::::::::::::::::::::::::::::::::::: 

# 8 Backlog Refinement

## 8.1. Introduction
To recap from our first [sprint](../learners/reference.md#sprint), you’ve learned that the [Product Owner](../learners/reference.md#product-owner) (P.O.) represents the needs of the [stakeholders](../learners/reference.md#stakeholder) and is responsible for creating and maintaining the [Product Backlog](../learners/reference.md#product-backlog). The P.O. defines the end-user requirements and works with the [Development Team](../learners/reference.md#development-team) and [Scrum Master](../learners/reference.md#scrum-master) to help capture these requirements as User Stories, prioritise and detail them, and break larger stories (Epics) into smaller actionable User Stories. This process of prioritising, detailing, and preparing User Stories for upcoming sprints is called [Backlog Refinement](../learners/reference.md#backlog-refinement). 

During the [Product Discovery phase](../episodes/requirements.md), you already practised a form of backlog refinement ([recap](../episodes/requirements.md#readiness-for-the-first-sprint-planning)): you prioritised the top-priority MVP stories, wrote them clearly with descriptions and acceptance criteria, and made them ready for the first Sprint Planning. In this lesson, we will build on that knowledge and prepare for the next Sprint Planning meeting.

Agile ways of working encourage a mindset where change is expected and embraced. Backlog refinement is an ongoing activity to ensure the [backlog](../learners/reference.md#backlog) stays relevant, prioritised, and ready for upcoming sprints. 

Typically, backlog refinement takes place before each Sprint Planning meeting, often every two weeks, and lasts around 30 minutes. The P.O. may also refine the backlog at any time — for example, when new feedback comes in from customers or other stakeholders within the business.

The main goals of backlog refinement are to help you:

1. Keep the product backlog prioritised so the most important items are at the top.
2. Break large stories into smaller, more manageable pieces.
3. Ensure top-priority stories are clearly defined, with actionable acceptance criteria, and are ready for Sprint Planning.

Backlog refinement meetings are usually run by the P.O., with support from the Scrum Master and at least one member of the [Development Team](../learners/reference.md#development-team). Not every team member needs to attend, but it is important to have someone technical present — such as a lead developer or architect to provide input on technical feasibility and help ensure stories are well-defined and ready for development.


::::::::::::::::::::::::::::::::::::: challenge 

## Challenge 1: Refine your Backlogs (5 minutes)

**Goal:** Ensure all current User Stories for existing personas are up-to-date, prioritised, and ready for Sprint Planning.

In your teams:

1. Look through all existing User Stories in the product [backlog](../learners/reference.md#backlog) (represented as a User Story Map) and see if you need to add any further ones based on what you now understand of the product, any challenges, or new requirements (e.g., clarifications or missing details in existing user journeys).
2. Split large or unclear User Stories into smaller, actionable tasks.
3. Make sure every User Story is correctly grouped under the right Epic.
4. Reassess Priorities (Check whether priority levels need to change) and update MoSCoW labels accordingly:
   - This might be based on any User Stories that have been added. 
   - It may be based on things you learnt during the previous Sprint.
   - It may be based on external factors or new risks that have been identified.
5. For the top-priority User Stories, ensure details and acceptance criteria are added and clear.
  
**Further Instructions**

- Entire Team: engage with your P.O. to confirm any changes in priorities or new demands, and refine your work accordingly.
- Scrum Masters: ensure that all members of the team are involved.


:::::::::::::::::::::::::::::::::::::


::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor

## INSTRUCTOR NOTE

**Keep an eye on the MVP’s progress after each sprint**

If the number of items is low and the team does not have enough work for the upcoming sprint, consider extending the scope by adding stories for another persona. Otherwise, this section given below can be skipped.

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::


::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: callout

**Keep an eye on the MVP’s progress after each sprint**

If the number of items is low and the team does not have enough work for the upcoming sprint, consider extending the scope by adding stories for another persona. Otherwise, this section (**6.2. Extending MVP Value Across Users**) given below can be skipped.

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::


## 8.2. Extending MVP Value Across Users

Throughout this course, your goal has been to work toward a [Minimum Viable Product](../learners/reference.md#minimum-viable-product) (MVP), also referred to as the first release — the smallest version of the product that still delivers real, usable value.

As a recap from the [Product Discovery](../episodes/requirements.md) chapter, you created your product backlog (as a User Story Map) and developed your first release plan focused on your top-priority user identified in [Challenge 2: Ranking the User Types / Personas for the required Product](../episodes/requirements.md##challenge-2-ranking-the-user-types-personas-for-the-required-product-5-minutes). The purpose of this was to help you deliver real, end-to-end value for that single user, allowing you to test assumptions and ensure the product works fully for that user before expanding to others.

In real-world projects, teams rarely have unlimited time, budget, or resources to satisfy every user at once. Agile encourages you to make strategic choices — deciding which user’s needs will deliver the most value first. This approach helps you focus limited resources where they’ll have the greatest impact. 

Now, you’ll revisit your MVP and learn how to extend its value to additional essential users. A fully functional MVP must include the minimum features required for all essential users to make the system work end-to-end.

**For example**, _a Rental Booking product can’t operate with only the guest’s features — it must also include the host’s basic functionality to complete the booking process._

In this section, you’ll expand your Product Backlog (using your User Story Map) to cover the next-highest-priority user. This exercise will help your MVP evolve into a more balanced, ecosystem-ready product that supports all key personas, while continuing to deliver value incrementally.


::::::::::::::::::::::::::::::::::::: challenge 

## Challenge 2: Extend and Refine Your Product Backlog and Release Plan for Other Personas (10 minutes)

In your teams:

1. Review MVP Coverage

   - Ask: does the current MVP still support all essential users and complete the main user journeys?
   - Identify any missing interactions or dependencies that would prevent the MVP from functioning end-to-end.

2. Decide Whether to Extend

   - If gaps exist or priorities have shifted, move to the next-highest-priority user identified earlier in [Challenge 2: Ranking the User Types / Personas for the required product](../episodes/requirements.md#user-personas) ([Product Discovery phase](../episodes/requirements.md)).
   - Extend your User Story Map by adding this user’s activities, epics, and new user stories.

3. Prioritise New Stories

   - Apply MoSCoW labels to all new stories, organise them from high priority (Must-have) to low priority (Won’t-have), and decide which stories belong in the MVP.
   - For any stories added to the MVP, refine them by writing clear descriptions and acceptance criteria using the Gherkin syntax (Given / When / Then) (recap [here](../episodes/requirements.md#break-down-epics-into-user-stories)) to prepare them for Sprint Planning.
  
**Further Instructions**

- Entire Team: engage with your Facilitator (acting Product Owner) throughout the activity
- Scrum Masters: ensure that all members of the team are involved

:::::::::::::::::::::::::::::::::::::


::::::::::::::::::::::::::::::::::::: callout

There are a number of terms used to mean __[Backlog Refinement](../learners/reference.md#backlog-refinement)__. 

Others are __"Backlog Enhancement"__, __"Backlog Grooming"__ or __"Backlog Pruning"__. 

::::::::::::::::::::::::::::::::::::: 


Our [Product Backlog](../learners/reference.md#product-backlog) is once more up to date with the latest set of requirements from the [Stakeholder(s)](../learners/reference.md#stakeholder) broken down into User Stories. We are now ready to do the [Sprint Planning](../learners/reference.md#sprint-planning)  meeting, where we will select the next subset of User Stories to go into the [Sprint Backlog](../learners/reference.md#sprint-backlog), and we can return to the beginning of the chapter to do this.

::::::::::::::::::::::::::::::::::::: keypoints 

- At the start of each sprint, there is a [Sprint Planning](../learners/reference.md#sprint-planning) Meeting
- The Sprint Planning Meeting is attended by the [Scrum Team](../learners/reference.md#scrum-team): The [Product Owner](../learners/reference.md#product-owner), [Scrum Master](../learners/reference.md#scrum-master) and [Development Team](../learners/reference.md#development-team)
- The [Product Owner](../learners/reference.md#product-owner) ensures that the highest priority User Stories are highlighted.
- The [definition of done](../learners/reference.md#definition-of-done) (DoD) is a shared set of criteria that determines when a product increment is complete and ready for release.
- A clear DoD ensures quality, minimizes rework, and aligns team members on expectations for completion.
- DoD should be collaboratively defined, visible, and regularly updated as the team learns and evolves.
- The Development Team add a story point estimate for each User Story. One way to do this is by playing Planning Poker.
- The Development Team collectively decide on which User Stories will go into the upcoming Sprint and agree to a [Sprint Goal](../learners/reference.md#sprint-goal), thus creating a [Kanban](../learners/reference.md#kanban-workflow) style [Sprint Backlog](../learners/reference.md#sprint-backlog).
- Developers select Stories from the Sprint Backlog to work on during the Sprint Development, in order to achieve the Sprint Goal.
- Work is managed using the Kanban board by assigning Stories and moving them across columns.
- Blocked Stories must be moved to the "Blocked" column, with clear comments explaining the issue, to allow Developers to pick up other work.
- Teams agree on ways of working that encourage collaboration and apply improvements identified during the Sprint Retrospective.
- The Scrum Master ensures the team follows the agreed process, manages time, and supports effective collaboration.
- [Sprint Review Meetings](../learners/reference.md#sprint-review) give the [Scrum Team](../learners/reference.md#scrum-team) the chance to demonstrate the latest [Product Increment](../learners/reference.md#increment).
- They are useful for checking the product is meeting the current requirements and to assist with refining the Backlog.
- Sprint Retrospectives provide a structured opportunity for the team to reflect, learn, and improve processes.  
- Reviewing past action items ensures continuity, accountability, and progress before planning the next sprint.  
- Sprint Velocity is a supportive metric for planning achievable workloads and identifying trends in team performance.  
- Effective retrospectives rely on facilitation, collaboration, prioritisation, and psychological safety to encourage honest reflection.

::::::::::::::::::::::::::::::::::::::::::::::::
