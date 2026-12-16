**Foo2Go: Understanding Customer Perceptions from Survey Data**

A food-retail company operates a network of smart vending machines that offer fresh meals, beverages, and snacks in high-traffic locations such as offices, campuses, hospitals, and transit hubs. Unlike traditional vending machines, these units emphasize freshness, convenience, and digital payment, positioning the company as a modern alternative to cafeterias and convenience stores.

As competition in ready-to-eat food intensifies and customer expectations rise, management is increasingly concerned about whether the service is delivering on its value proposition. While sales data reveal what customers buy, they provide limited insight into how customers perceive the service and why satisfaction may differ across dimensions.

**The Survey Data**

As the company’s smart vending network matured, management recognized the limits of relying solely on transactional data. While machine-level sales logs captured what was purchased, they could not explain why customers chose to buy—or chose to walk away. The customer survey was designed as a diagnostic market research tool to capture how customers perceive the smart vending service, to break down those perceptions into actionable service attributes, and to assess how these perceptions relate to self-reported behaviors that signal future performance, such as repeat usage and walk-away decisions.

The survey followed standard practices in service and customer experience research. Each observation corresponds to a single respondent who has used the company's smart vending machines. Respondents were recruited from active users across multiple locations nationwide. Most evaluative questions used Likert-type rating scales, allowing customers to express degrees of agreement or satisfaction rather than binary judgments. This structure supports comparison across attributes and aggregation across respondents. The survey instrument consisted of four main sections:

- **Overall Evaluation:** Respondents provided an overall assessment of their experience with the smart vending service. This measure serves as a summary indicator of customer sentiment and functions as a benchmark against which attribute-level ratings can be interpreted.

- **Attribute-Level Perceptions**: These attributes were chosen because they are both managerially actionable and costly to improve, making trade-offs unavoidable.

  - Product quality, capturing perceptions of freshness, taste, and reliability of items.

  - Product variety, capturing perceptions of assortment breadth and choice availability

<!-- -->

- **Behavioral Indicators:** To move beyond attitudes, the survey included questions capturing key self-reported behaviors and intentions, such as:

  - Whether the respondent had ever left a machine without making a purchase

  - Their likelihood of revisiting the vending machine in the future

- **Contextual and Demographic Variables:** The survey also recorded contextual information that enables structured comparisons, including time period (survey date), geographic region, product category, and basic demographics (e.g., age group, gender).

**Managerial Context**

Senior management faces a strategic but inherently ambiguous question: How do customers perceive the company’s service, and where should the firm focus its improvement efforts going forward?

Answering this question involves two closely linked challenges. First, customer perceptions must be measured and synthesized in a way that is systematic and interpretable rather than anecdotal. Second, given limited operational and investment resources, management must determine which dimensions of the service merit priority attention. Improving every aspect of the offering is neither feasible nor desirable; the firm must instead identify where targeted improvements are most likely to generate meaningful gains in customer experience and long-term performance.

**Your Task**

In this case, you will act as an analytics team supporting senior management through data visualization. Your objective is not simply to describe the survey results, but to diagnose the company’s most important customer-experience problems and recommend where management should focus its limited improvement resources.

Begin by examining the overall distributions of quality ratings, variety ratings, revisit likelihood, and walk-away behavior. Then analyze whether these patterns change over time, using monthly trends in customer perceptions and behavioral outcomes. Next, assess whether quality and variety are associated with key customer behaviors by comparing ratings across revisit and walk-away groups. After identifying the more important service dimension, investigate whether the problem is concentrated in specific product categories, regions, or time periods. Finally, examine why customers leave without purchasing and whether customers’ stated priorities support your proposed recommendation. Based on your analysis, recommend one primary improvement priority and one secondary priority, clearly explaining what management should improve, where it should focus, and why.

Using a small set of clear visualizations, you should present the relevant metrics for each business problem and explain how the evidence supports your recommendation. Your final analysis should distinguish between descriptive findings—for example, which attributes receive lower ratings—and managerial priorities—namely, which problems are most closely related to lost purchases and future revisit intentions.

**Exhibit 1 Customer Survey Data: Variable Definitions**

| **Variable Name** | **Description** |
|:--:|----|
| RespondentID | Unique identifier for each survey respondent. |
| Gender | Self-reported gender of the respondent. |
| AgeGroup | Age category of the respondent (grouped). |
| SurveyDate | Date when the survey response was recorded. |
| SignupDate | Date when the respondent first registered or began using the service. |
| TenureMonths | Length of time (in months) the respondent has been a customer at the time of the survey. |
| Region | Geographic region where the respondent primarily uses the smart vending machines. |
| QualityRating | Overall rating of perceived product quality across all items. |
| VarietyRating | Overall rating of perceived product variety across all items. |
| Quality_MealBox | Rating of product quality for meal box items. |
| Variety_MealBox | Rating of product variety for meal box items. |
| Quality_LightFood | Rating of product quality for light food or snack items. |
| Variety_LightFood | Rating of product variety for light food or snack items. |
| Quality_Beverage | Rating of product quality for beverage items. |
| Variety_Beverage | Rating of product variety for beverage items. |
| NumPurchasesLastMonth | Number of purchases made by the respondent in the most recent month. |
| PurchaseFrequency | Self-reported frequency of using the vending machines. |
| LikelihoodRevisit | Likelihood that the respondent will revisit the vending machine in the future. |
| CheckBeforeVisit | Indicator of whether the respondent checks available products before visiting. |
| VisitDecisionBasedOnWebsite | Indicator of whether the visit decision was influenced by information shown online. |
| Importance_Promotion | Importance placed on promotions or discounts when deciding to purchase. |
| Importance_ProductQuality | Importance placed on product quality. |
| Importance_ProductVariety | Importance placed on product variety. |
| Importance_FullyStocked | Importance placed on machines being fully stocked. |
| Importance_RareProducts | Importance placed on the availability of rare or unique products. |
| Importance_DisplayTidy | Importance placed on clean and well-organized product displays. |
| Importance_FamiliarProducts | Importance placed on the availability of familiar products. |
| EverLeftWithoutPurchasing | Indicator of whether the respondent has ever left a machine without making a purchase. |
| Reason_PriceTooHigh | Indicator that high prices were a reason for not purchasing. |
| Reason_NothingInteresting | Indicator that lack of appealing products was a reason for not purchasing. |
| Reason_OutOfStock | Indicator that out-of-stock items were a reason for not purchasing. |
| Reason_NoNewProducts | Indicator that lack of new products was a reason for not purchasing. |
| Reason_JustBrowsing | Indicator that the respondent was only browsing. |
| Reason_UnappealingLooks | Indicator that product appearance discouraged purchase. |
