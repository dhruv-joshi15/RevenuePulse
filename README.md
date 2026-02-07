RevenuePulse – Sales Intelligence & Decision Engine

RevenuePulse is a lightweight sales intelligence prototype designed to help CROs and Revenue Leaders understand why win rates fluctuate, what is hurting pipeline quality, and where to focus for revenue improvement.

This project simulates a real-world problem faced by B2B SaaS sales teams and demonstrates how data-driven insights can be translated into clear, actionable decisions, not just models.

1. Problem Framing
The real business problem

The core issue is not pipeline volume, but pipeline quality and execution consistency.

While total deal volume remains healthy, win rates have become volatile, making revenue outcomes harder to predict. This volatility suggests underlying issues in qualification quality, deal progression, or segment-level performance rather than a simple decline in sales effort.

## Key questions the system should answer for a CRO

Is win rate actually declining, or becoming more volatile?
Which segments (lead source, industry, region, deal stage) are hurting or improving win rate?
Are deals taking longer to close, and how does that affect conversion?
Are we winning the right deals in terms of revenue impact?

## Metrics that matter most

Deal win rate (trend and volatility)
ACV-weighted win rate
Sales cycle length and changes over time
Segment-level win rates by lead source, industry, region, and deal stage

## Key assumptions

Closed deals are representative of broader pipeline behavior
Deal stages are applied consistently across reps
External factors such as pricing changes or seasonality are not explicitly modeled

2. Data Exploration & Business Insights

Exploratory analysis was performed using Python (see notebooks/01_eda_insights.ipynb).

### Insight 1: Win rate is becoming volatile rather than steadily declining

Monthly win rate does not show a consistent downward trend. Instead, recent quarters exhibit sharper dips and recoveries, indicating instability in deal quality or execution rather than uniform underperformance.

Why it matters:
Volatile win rates reduce forecast reliability and often mask deeper segment-level issues.

Action:
Investigate which deal segments are driving volatility instead of applying blanket performance interventions.

### Insight 2: Partner-sourced deals underperform other lead sources

Partner deals show the lowest win rate despite contributing similar pipeline volume.

Why it matters:
A growing partner pipeline can inflate perceived pipeline health while silently reducing conversion efficiency.

Action:
Audit partner qualification criteria and introduce stricter acceptance or segmentation rules.


### Insight 3: Win probability drops sharply after 30 days in the pipeline

Deals closing within 30 days have the highest win rate. Once deals exceed this threshold, win probability drops and does not recover.

Why it matters:
Long-running deals consume sales capacity and reduce overall efficiency.

Action:
Introduce early-stage deal acceleration playbooks and enforce requalification or exit rules for stalled deals.


3. Custom Metrics
Custom Metric 1: ACV-Weighted Win Rate

ACV-weighted win rate measures the share of total potential revenue that is successfully closed.

In this dataset, ACV-weighted win rate is slightly higher than raw deal win rate, indicating that higher-value deals close more reliably than smaller ones.

Why it matters:
Deal count alone can be misleading; revenue quality is equally important.


## Custom Metric 2: Sales Cycle Inflation Index

This metric compares recent median sales cycle length to an earlier baseline.

The index is significantly above 1, indicating that deals are taking substantially longer to close over time.

Why it matters:
Longer sales cycles reduce win probability and increase forecasting uncertainty.


4. Decision Engine – Win Rate Driver Analysis
## Problem definition

Identify which factors most strongly influence win probability so leadership can prioritize corrective actions.

## Approach

Built an explainable logistic regression model
Used deal attributes such as industry, region, lead source, deal stage, sales cycle length, and deal amount
Focused on coefficient direction and magnitude rather than predictive accuracy

## Outputs

The decision engine generates:

win_rate_drivers.csv: ranked drivers with positive and negative impact
driver_summary.md: human-readable summary of top factors hurting and improving win rate
monthly_win_rate.csv: trend artifact used for monitoring

How a sales leader would use this

Identify which segments to fix first (e.g., partner deals, qualification stage)
Reinforce high-performing verticals (e.g., FinTech)
Introduce targeted playbooks instead of generic sales pressure

5. Mini System Design – Sales Insight & Alert System
## High-level architecture

Data ingestion from CRM
Feature preparation and metric computation
Driver analysis execution
Alert generation and reporting

## Example alerts

Qualification stall alert when deals remain in “Qualified” stage too long
Partner pipeline quality alert when partner win rate drops below baseline
Sales cycle inflation alert when median cycle time spikes
Vertical focus alert when high-performing industries receive low pipeline share

## Execution cadence

Weekly batch execution for insights
Monthly trend reporting for leadership

## Failure cases and limitations

Changes in sales process or stage definitions may invalidate comparisons
Data drift in lead sources or regions may reduce model reliability
External market or pricing changes are not explicitly modeled

6. Reflection
## Weakest assumptions

Closed deals are assumed to represent current pipeline behavior
Deal stage consistency across reps is assumed but not validated

## What would break in production

Major CRM schema changes
Rapid shifts in go-to-market strategy
Inconsistent stage usage across teams

## What I would build next in one month

Stage progression analysis to detect where deals stall
Segment-level causal analysis using historical baselines
Alert thresholds learned dynamically from past performance

## Least confident part

Interpreting deal stage impact without full stage history data


### How to Run
pip install -r requirements.txt
python src/decision_engine.py


Outputs will be written to the outputs/ directory.


## Notes

This project emphasizes decision intelligence and business usefulness over model complexity, aligning with how modern sales analytics systems are built and used in practice.