---
title: "Demand Forecasting Software Development: Machine Learning for Retail and Wholesale Planning"
keywords: "demand forecasting software development, machine learning demand forecasting, sales forecasting model, inventory forecasting software, custom forecasting solution"
buyer_stage: "Consideration"
target_persona: "Supply Chain Director / Head of Data"
---

# Demand Forecasting Software Development: Machine Learning for Retail and Wholesale Planning

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Demand Forecasting Software Development: Machine Learning for Retail and Wholesale Planning",
  "description": "A practical guide to building demand forecasting software for retail and wholesale: why spreadsheets and simple averages fall short, defining forecast granularity and horizons, data requirements, statistical and machine learning methods, global models, promotions and external drivers, new products, intermittent demand, evaluating accuracy and bias, from forecast to replenishment decisions, user adoption, architecture, MLOps and a roadmap.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-20",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/demand-forecasting-software"},
  "about": [{"@type": "Thing", "name": "Demand forecasting"}, {"@type": "Thing", "name": "Time series forecasting"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Hyndman and Athanasopoulos: Forecasting: Principles and Practice", "url": "https://otexts.com/fpp3/"},
    {"@type": "CreativeWork", "name": "M5 Forecasting Competition", "url": "https://mofc.unic.ac.cy/m5-competition/"},
    {"@type": "CreativeWork", "name": "Prophet", "url": "https://facebook.github.io/prophet/"},
    {"@type": "CreativeWork", "name": "Darts time series library", "url": "https://unit8co.github.io/darts/"},
    {"@type": "CreativeWork", "name": "Nixtla open-source forecasting", "url": "https://nixtlaverse.nixtla.io/"},
    {"@type": "CreativeWork", "name": "scikit-learn", "url": "https://scikit-learn.org/stable/"}
  ]
}
</script>

In a wholesale company's purchasing department, the monthly forecast is a spreadsheet. It takes last year's sales per item, adds a growth percentage, and then the buyers adjust the numbers they distrust, which is most of them. For a few thousand fast movers this works reasonably. For the long tail of slow movers, seasonal items and products in promotion, it does not. Warehouses fill with stock that does not sell, while popular items run out during peaks. Every percentage point of forecast error ties up working capital or loses sales.

Demand forecasting is one of the most mature and valuable applications of data science in business. Statistical methods have been refined for decades, and machine learning models have shown strong results in large forecasting competitions on retail data. Yet many forecasting projects fail to change decisions, because the models are disconnected from how planners work, the data is incomplete or the forecast is evaluated with the wrong metrics. This guide explains how to build forecasting software that improves stock, service levels and planner productivity.

## Key Takeaways

- **Start from decisions**: forecasts exist to drive purchasing, replenishment, production and staffing. Define granularity and horizon from those decisions.
- **Data quality and history matter more than model choice**: sales, stockouts, promotions, prices, calendar events and product hierarchies.
- **Benchmark against simple methods.** A sophisticated model must beat seasonal naive and exponential smoothing baselines.
- **Global machine learning models** trained across many items often outperform item-by-item models for large assortments.
- **Measure accuracy and bias** with appropriate metrics, per segment and horizon.
- **Integrate with planning workflows** and let planners adjust forecasts with recorded reasons.
- **Treat forecasting as a product** with monitoring and retraining, not as a one-off model.

## Why Spreadsheets and Averages Fall Short

Simple methods struggle with:

- **Seasonality and trends** that shift over time.
- **Promotions and price changes**, which create spikes and post-promotion dips.
- **Stockouts**, which hide true demand: zero sales may mean no demand or no stock.
- **New products** without history.
- **Intermittent demand** for slow movers with many zero periods.
- **Scale**: tens of thousands of items across locations, which planners cannot review individually.
- **External drivers**: weather, holidays, events and economic conditions.

Planners compensate with judgement, but time limits how many items they can review. Forecasting software automates the routine and focuses human attention where it adds value.

## Defining the Forecasting Problem

| Dimension | Questions |
| --- | --- |
| Granularity | Item, item-location, item-channel, category? Daily, weekly, monthly? |
| Horizon | How far ahead: next week for replenishment, months for purchasing, a year for budgeting? |
| Lead times | How long between ordering and availability? |
| Decisions | Purchase orders, store replenishment, production plans, workforce planning? |
| Hierarchies | Products, locations, customers and channels, and how forecasts aggregate |
| Uncertainty | Do decisions need point forecasts or ranges, for example for safety stock? |

Different decisions may need different forecasts: weekly item-store forecasts for replenishment and monthly category forecasts for budgeting. Hierarchical forecasting techniques reconcile these levels so they are consistent.

## Data Requirements

Typical inputs:

- **Sales history** at the required granularity, ideally several years to capture seasonality.
- **Stock availability**, to identify periods when sales were constrained by stockouts.
- **Prices and promotions**: discounts, promotion types, displays, advertising.
- **Product attributes and hierarchies**: category, brand, size, lifecycle stage.
- **Location attributes**: store size, region, format.
- **Calendar**: holidays, school vacations, paydays, regional events.
- **External data** where relevant: weather, events, macro indicators.
- **Planned events**: upcoming promotions, assortment changes, store openings.

Data cleaning is often the largest effort: correcting returns, splitting bundles, handling product replacements and estimating demand during stockouts.

## Methods: From Statistics to Machine Learning

The freely available textbook "Forecasting: Principles and Practice" by Rob Hyndman and George Athanasopoulos is an excellent reference on statistical forecasting methods and evaluation. Main families:

| Method family | Examples | Strengths | Limitations |
| --- | --- | --- | --- |
| Baselines | Naive, seasonal naive, moving averages | Simple, robust, essential benchmarks | Ignore drivers |
| Exponential smoothing and ARIMA | ETS, ARIMA, seasonal variants | Well understood, good for regular series | One model per series, limited use of external drivers |
| Decomposition and additive models | Prophet and similar | Handles seasonality, holidays and trend changes, easy to use | Not always most accurate, limited cross-item learning |
| Machine learning (tree-based) | Gradient boosting on engineered features | Uses many drivers, learns across items | Requires feature engineering and careful validation |
| Deep learning | Neural forecasting models | Learns complex patterns across many series | Needs data, compute and expertise |
| Intermittent demand methods | Croston-type and related methods | Designed for many zero periods | Limited driver use |

Open-source libraries such as Prophet, Darts and the Nixtla ecosystem provide implementations of many of these methods, while scikit-learn and gradient boosting libraries support feature-based machine learning approaches.

## Global Models Across Many Items

Traditional approaches fit one model per item. For large assortments, global models trained across all items learn shared patterns: how promotions affect demand in a category, how holidays shift sales, how new items ramp up. The M5 forecasting competition, based on Walmart sales data and organised by the Makridakis Open Forecasting Center, showed strong results for machine learning approaches, particularly gradient boosting models trained across many series, compared with traditional per-series methods. This does not mean machine learning always wins, but it is a strong option for retail and wholesale assortments with rich data.

## Promotions, Prices and External Drivers

Promotions are where forecasting software can create significant value:

- **Model promotion effects** with features such as discount depth, promotion type, display and advertising.
- **Capture cannibalisation**: promoting one product reduces sales of substitutes.
- **Capture halo effects**: promotions can increase sales of complementary products.
- **Model post-promotion dips**, when customers have stocked up.
- **Include price elasticity** for regular price changes.

Weather and events matter in categories such as beverages, garden products, clothing and fresh food. Include drivers only when they improve accuracy in backtests.

## New Products and Intermittent Demand

New products have no history. Approaches:

- **Analogous products**: use the history of similar items, based on attributes.
- **Attribute-based models**: global models predict demand from product characteristics.
- **Planner input** for initial volumes, combined with fast updating as sales arrive.

Intermittent demand, typical for spare parts and slow movers, needs dedicated methods and often probabilistic forecasts, because the question is less "how many per week" than "how likely is any demand, and how much stock covers it".

## Evaluating Forecasts

Use metrics that reflect business impact:

- **Scaled errors**, such as mean absolute scaled error, compare errors with a naive benchmark across items with different volumes.
- **Weighted percentage errors**, weighting by volume or value, so important items count more.
- **Bias**: systematic over- or under-forecasting, which drives excess stock or stockouts.
- **Probabilistic metrics** for forecast ranges, such as quantile loss, when safety stock depends on uncertainty.
- **Accuracy by segment**: fast movers, slow movers, new items, promotions, horizon.

Avoid plain mean absolute percentage error for items with low or zero sales, where it becomes unstable. Evaluate with time-based backtesting: train on data up to a point, forecast forward, compare with actuals, repeat over several periods. Always compare against baselines.

## From Forecast to Decision

A forecast alone does not reduce stock. Connect it to decisions:

- **Replenishment**: order quantities from forecast, current stock, open orders, lead times and service level targets.
- **Safety stock**: from forecast uncertainty and desired service level.
- **Purchasing**: aggregated forecasts for supplier orders and negotiations.
- **Production planning** and capacity.
- **Allocation** across stores or warehouses.

Measure the business outcome: service levels, stock levels, write-offs and lost sales, before and after.

## Planner Workflow and Adoption

Planners must trust and use the forecasts:

- **Exception-based workflows** highlight items where forecasts change significantly, accuracy is poor or risk is high, instead of showing every item.
- **Explanations**: show drivers behind forecasts, such as seasonality, promotions or trend.
- **Overrides with reasons**: let planners adjust forecasts and record why, then measure whether overrides improve accuracy.
- **Collaboration**: share forecasts with suppliers or sales teams where useful.
- **Training and feedback loops.**

Forecast value added analysis, comparing the accuracy of statistical forecasts with planner-adjusted ones, shows where human input helps and where it hurts.

## A Worked Example: A Wholesaler's Weekly Forecast

Consider a wholesaler of building supplies with around twenty thousand active items, three warehouses and both trade counter and online sales. The forecasting project starts with the decision it must support: weekly purchase orders to suppliers with lead times of one to eight weeks. The team cleans three years of sales, splits returns from genuine sales, flags weeks where items were out of stock and links promotion data from the commercial calendar. Backtests over the last year compare four approaches: the existing spreadsheet logic, seasonal naive, exponential smoothing per item and a global gradient boosting model using item attributes, seasonality, promotions, weather for outdoor categories and regional holidays.

The global model gives the best scaled accuracy for fast and medium movers and handles promotions much better, while a dedicated intermittent demand method works best for spare parts with sporadic sales. The final design combines both, selected per segment based on backtest results. Forecasts feed a replenishment calculation with service level targets per item class, and buyers review exceptions: items with large forecast changes, upcoming promotions and new products. Buyers' overrides are recorded with reasons and evaluated monthly; overrides for promotions with known customer deals improve accuracy, while routine "gut feeling" adjustments on stable items mostly do not, which leads to a change in the review guidelines. Over the following months the company tracks service levels, stock value and obsolete stock against the previous year. Buyers report that they spend less time copying numbers and more time negotiating with suppliers about the items the system flags as risky.

## Forecasting Under Uncertainty

Point forecasts give a single number, but decisions often depend on the range of possible outcomes. A fast-moving consumer item with stable demand needs little safety stock; a seasonal item with volatile demand needs much more for the same service level. Probabilistic forecasts, which estimate quantiles or full distributions, let replenishment logic set safety stock per item based on actual uncertainty rather than fixed rules of thumb. They also help communicate risk: telling a buyer that demand next month is likely between two values is more useful than a single number that will almost certainly be wrong.

## Handling Disruptions and Structural Breaks

Forecasting models learn from history, so they struggle when history stops being representative: a pandemic, a supply crisis, a competitor's exit or a major assortment change. Detect such breaks by monitoring forecast errors and bias closely, allow planners to apply temporary adjustments at category level, and consider excluding or down-weighting abnormal periods in training. After the disruption, retrain with recent data and compare models carefully, because the new normal may differ from both the old pattern and the disruption itself. Document every manual adjustment made during the disruption, with its reason and duration, so it can be removed deliberately later instead of lingering in the system for years.

## Architecture

A typical forecasting solution consists of:

- **Data pipelines** from ERP, point-of-sale, webshop, warehouse and promotion planning systems into a data platform.
- **Feature engineering** and data quality checks.
- **Model training and backtesting** pipelines, scheduled and versioned.
- **Forecast generation** at the required frequency, often weekly or daily.
- **Forecast store** with versions, accessible to planning tools.
- **Planning application** for review, overrides and approvals.
- **Integration back** to ERP or replenishment systems.
- **Monitoring** of data quality, accuracy and pipeline health.

Cloud data platforms and orchestration tools make this manageable at scale.

## MLOps and Continuous Improvement

Forecasting is never finished:

- **Monitor accuracy and bias** per segment after each cycle.
- **Detect data issues**, such as missing sales feeds or changed product codes.
- **Retrain** regularly and when patterns change, for example after market disruptions.
- **Version models and features**, with reproducible backtests.
- **Experiment** with new drivers and methods against the production model.

## Collaboration With Suppliers and Customers

Forecasts become more valuable when shared. Sending suppliers rolling forecasts for their items helps them plan capacity and can shorten lead times or improve reliability. Large customers in wholesale may share their own plans, for example project pipelines in construction or store openings in retail, which improves forecasts for those accounts. Define what is shared, at which level of detail and how often, and agree on confidentiality. Collaborative planning works best when both sides can see how forecasts change and why, rather than receiving a spreadsheet without context. A supplier portal or a scheduled data exchange through APIs or EDI keeps this sharing reliable and removes the manual effort that often causes collaboration initiatives to fade after a few months. Measuring supplier delivery performance against the shared forecasts closes the loop and gives both parties facts for their quarterly reviews.

## Explainability for Planners and Management

Machine learning models are sometimes seen as black boxes, which undermines trust. Practical explanations help: a breakdown of a forecast into baseline, seasonality, trend and promotion effects, a comparison with last year and with the previous forecast, and the main drivers that changed. Feature importance methods can show which factors influence forecasts in general, while per-item explanations show why a specific forecast moved. Management dashboards should present accuracy and bias trends per category alongside business outcomes, so discussions focus on decisions rather than on doubting the numbers.

## Build or Buy?

Packaged forecasting and replenishment software suits many retailers and wholesalers, especially when processes are standard. Custom development makes sense when:

- **Your business has unusual demand patterns** or drivers.
- **You need tight integration** with custom systems.
- **Forecasting is a competitive differentiator.**
- **You want ownership** of models and data pipelines.

A hybrid is common: custom forecasting models feeding a packaged planning or ERP replenishment module.

## A Roadmap

1. **Define decisions and metrics** with planners and finance.
2. **Assess and prepare data**, including stockouts and promotions.
3. **Establish baselines** and backtesting.
4. **Develop models** for priority segments.
5. **Pilot** with a group of planners and categories, comparing outcomes.
6. **Integrate** into planning workflows and replenishment.
7. **Scale** to more categories and locations.
8. **Operate** with monitoring and retraining.

## Common Mistakes

- Building models before defining the decisions they support.
- Ignoring stockouts, so models learn suppressed demand.
- Evaluating with unstable metrics or without baselines.
- Delivering forecasts planners cannot interpret or adjust.
- Measuring accuracy but not business outcomes.
- Treating the model as finished after deployment.
- Using one method for the whole assortment, although fast movers, slow movers and new items behave very differently.
- Keeping promotion plans in marketing spreadsheets that never reach the forecasting system.
- Hiding forecast uncertainty, so replenishment uses the same safety stock rules for stable and volatile items.

Better forecasts do not come from a single clever model. They come from clean data, honest evaluation, segment-specific methods and planners who trust the system enough to focus their expertise where it matters. Build for those conditions and the improvements in stock and service follow.

## How Manifera Builds Forecasting Solutions

Manifera develops demand forecasting software for retail, wholesale and manufacturing companies: data pipelines from ERP and sales systems, models from statistical baselines to global machine learning, rigorous backtesting, planner applications with explanations and overrides, and integration with replenishment and purchasing. Our data engineers and scientists in Ho Chi Minh City build and operate the pipelines, while our Amsterdam office at Herengracht 420 works with your supply chain and finance teams. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Supply chain director) How much can better forecasting improve our stock levels?

It depends on current accuracy, assortment and processes. Measure baseline accuracy, bias, stock and service levels, then pilot improved forecasts on selected categories and compare outcomes before scaling.

### (Scenario: Head of data choosing methods) Should we use machine learning or classical statistics?

Benchmark both. Classical methods are strong for regular series; global machine learning models often perform well for large assortments with promotions and drivers. Always compare against simple baselines.

### (Scenario: Planner) Will the system replace our judgement?

No. It automates routine forecasts and highlights exceptions. Planners add knowledge about events and customers, and override analysis shows where their adjustments improve accuracy.

### (Scenario: CFO) How do we know the forecast is good enough?

Track scaled accuracy and bias per segment and horizon, and link them to business outcomes such as service level, stock value and write-offs.

### (Scenario: Marketing manager planning promotions) How should marketing work with forecasting?

Share promotion plans early with details such as discount, timing and channels, so forecasts and stock can be prepared. CEO Herre Roelevink notes that well-prepared promotions avoid stockouts that frustrate customers and damage reviews and visibility online.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Supply chain director) How much can better forecasting improve our stock levels?", "acceptedAnswer": {"@type": "Answer", "text": "It depends; measure a baseline and pilot on selected categories."}},
    {"@type": "Question", "name": "(Scenario: Head of data choosing methods) Should we use machine learning or classical statistics?", "acceptedAnswer": {"@type": "Answer", "text": "Benchmark both against simple baselines."}},
    {"@type": "Question", "name": "(Scenario: Planner) Will the system replace our judgement?", "acceptedAnswer": {"@type": "Answer", "text": "No, it automates routine work and highlights exceptions."}},
    {"@type": "Question", "name": "(Scenario: CFO) How do we know the forecast is good enough?", "acceptedAnswer": {"@type": "Answer", "text": "Track scaled accuracy and bias and link them to business outcomes."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager planning promotions) How should marketing work with forecasting?", "acceptedAnswer": {"@type": "Answer", "text": "Share promotion plans early with details."}}
  ]
}
</script>
