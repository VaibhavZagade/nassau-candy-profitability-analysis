-- ================================================================
--  NASSAU CANDY DISTRIBUTOR — PROFITABILITY ANALYSIS
-- ================================================================
--
--  PROJECT OBJECTIVE
--  -----------------
--  Analyze product and division profitability to guide pricing,
--  cost, and product portfolio decisions.
--
--  BUSINESS PROBLEM
--  ----------------
--  - Which product lines deliver the highest gross margin?
--  - Are high-sales products actually profitable?
--  - How does profitability vary across divisions?
--  - Which products represent margin risk?
--
--  AUTHOR : Vaibhav Zagade  |  Data Analyst | Python · SQL · Power BI
-- ================================================================

USE nassau_candy;


-- ================================================================
--  SECTION 1 : DATA CLEANING & VALIDATION
-- ================================================================

SET SQL_SAFE_UPDATES = 0;
-- Remove invalid records (zero or negative sales/units)
DELETE FROM `nassau candy distributor`
WHERE `Sales` <= 0 OR `Units` <= 0;

-- Standardize text labels (remove hidden spaces)
UPDATE `nassau candy distributor` SET `Product Name`  = TRIM(`Product Name`);
UPDATE `nassau candy distributor` SET `Division`       = TRIM(`Division`);
UPDATE `nassau candy distributor` SET `Region`         = TRIM(`Region`);
UPDATE `nassau candy distributor` SET `State/Province` = TRIM(`State/Province`);

-- Check completeness of critical columns
SELECT
    SUM(CASE WHEN `Product Name` IS NULL THEN 1 ELSE 0 END) AS missing_product,
    SUM(CASE WHEN `Division`     IS NULL THEN 1 ELSE 0 END) AS missing_division,
    SUM(CASE WHEN `Sales`        IS NULL THEN 1 ELSE 0 END) AS missing_sales
FROM `nassau candy distributor`;

-- INSIGHT: The dataset is clean and complete, with no invalid or
-- missing critical values. The analysis can proceed with confidence.


-- ================================================================
--  SECTION 2 : PRODUCT-LEVEL PROFITABILITY
-- ================================================================

-- Full profitability summary for every product
SELECT
    `Product Name`,
    `Division`,
    ROUND(SUM(`Sales`), 2)        AS total_sales,
    ROUND(SUM(`Gross Profit`), 2) AS total_profit,
    SUM(`Units`)                  AS total_units,
    ROUND(SUM(`Gross Profit`) / SUM(`Sales`) * 100, 2) AS gross_margin_pct,
    ROUND(SUM(`Gross Profit`) / SUM(`Units`), 2)       AS profit_per_unit
FROM `nassau candy distributor`
GROUP BY `Product Name`, `Division`
ORDER BY total_profit DESC;

-- INSIGHT: The top products are all Wonka Bars, each delivering both
-- high profit and a strong margin (65%+). The bottom products such as
-- SweeTARTS, Nerds, and Fun Dip contribute almost no profit.
-- RECOMMENDATION: Wonka Bars are the company's cash cows; protect their
-- supply and prioritize them in marketing. Review the weakest products
-- for possible discontinuation to reduce inventory complexity.


-- Top 5 products by gross profit
SELECT
    `Product Name`,
    ROUND(SUM(`Gross Profit`), 2) AS total_profit,
    ROUND(SUM(`Gross Profit`) / SUM(`Sales`) * 100, 2) AS gross_margin_pct
FROM `nassau candy distributor`
GROUP BY `Product Name`
ORDER BY total_profit DESC
LIMIT 5;

-- INSIGHT: Just five products drive the overwhelming share of profit.
-- RECOMMENDATION: These five products are the core of the business and
-- should never run out of stock.


-- Low-profit products (discontinuation review)
SELECT
    `Product Name`,
    ROUND(SUM(`Sales`), 2)        AS total_sales,
    ROUND(SUM(`Gross Profit`), 2) AS total_profit
FROM `nassau candy distributor`
GROUP BY `Product Name`
ORDER BY total_profit ASC
LIMIT 5;

-- INSIGHT: The lowest products generate negligible profit despite
-- taking up catalog and inventory space.
-- RECOMMENDATION: Evaluate these for discontinuation or repositioning,
-- freeing resources for the high-performing products.


-- ================================================================
--  SECTION 3 : DIVISION-LEVEL PERFORMANCE
-- ================================================================

SELECT
    `Division`,
    ROUND(SUM(`Sales`), 2)        AS total_sales,
    ROUND(SUM(`Gross Profit`), 2) AS total_profit,
    ROUND(SUM(`Gross Profit`) / SUM(`Sales`) * 100, 2) AS avg_margin_pct,
    COUNT(DISTINCT `Product Name`) AS num_products
FROM `nassau candy distributor`
GROUP BY `Division`
ORDER BY total_profit DESC;

-- INSIGHT: The Chocolate division generates roughly 95% of total profit
-- at a strong ~67% margin. The "Other" division has the weakest margin
-- at about 45%, while Sugar is very small but maintains a healthy margin.
-- RECOMMENDATION: Protect and prioritize the Chocolate division. The low
-- margin in the "Other" division signals a structural cost issue that
-- needs cost renegotiation or repricing.


-- ================================================================
--  SECTION 4 : PROFIT CONCENTRATION (PARETO / 80-20 ANALYSIS)
-- ================================================================

SELECT
    `Product Name`,
    total_profit,
    ROUND(SUM(total_profit) OVER (ORDER BY total_profit DESC)
          / SUM(total_profit) OVER () * 100, 1) AS cumulative_profit_pct
FROM (
    SELECT `Product Name`, ROUND(SUM(`Gross Profit`), 2) AS total_profit
    FROM `nassau candy distributor`
    GROUP BY `Product Name`
) p
ORDER BY total_profit DESC;

-- INSIGHT: A classic 80/20 pattern emerges — about 4 products generate
-- ~80% of all profit, and roughly 5 generate ~95%.
-- RECOMMENDATION: Profit is dangerously concentrated in a few products.
-- While these stars must be protected, the company carries over-
-- dependency risk and should gradually diversify its profitable base.


-- ================================================================
--  SECTION 5 : REGIONAL & GEOGRAPHIC ANALYSIS
-- ================================================================

-- Profit by region
SELECT
    `Region`,
    ROUND(SUM(`Sales`), 2)        AS total_sales,
    ROUND(SUM(`Gross Profit`), 2) AS total_profit,
    ROUND(SUM(`Gross Profit`) / SUM(`Sales`) * 100, 2) AS margin_pct
FROM `nassau candy distributor`
GROUP BY `Region`
ORDER BY total_profit DESC;

-- INSIGHT: The Pacific and Atlantic regions lead in profit, while the
-- Gulf region trails behind.
-- RECOMMENDATION: Maintain strong service in the leading regions. The
-- underperforming Gulf region may benefit from targeted marketing or a
-- distribution review.


-- Top 10 states by profit (over-dependency check)
SELECT
    `State/Province`,
    ROUND(SUM(`Gross Profit`), 2) AS total_profit,
    ROUND(SUM(`Gross Profit`)
          / (SELECT SUM(`Gross Profit`) FROM `nassau candy distributor`) * 100, 2) AS pct_of_total
FROM `nassau candy distributor`
GROUP BY `State/Province`
ORDER BY total_profit DESC
LIMIT 10;

-- INSIGHT: A small number of states contribute a large share of profit.
-- RECOMMENDATION: Monitor this geographic concentration; heavy reliance
-- on a few states is a risk if regional demand shifts.


-- ================================================================
--  SECTION 6 : COST STRUCTURE DIAGNOSTICS
-- ================================================================

SELECT
    `Product Name`,
    ROUND(AVG(`Cost` / `Sales`) * 100, 2) AS avg_cost_ratio_pct,
    ROUND(SUM(`Gross Profit`) / SUM(`Sales`) * 100, 2) AS gross_margin_pct
FROM `nassau candy distributor`
GROUP BY `Product Name`
ORDER BY avg_cost_ratio_pct DESC;

-- INSIGHT: Most products keep cost well under control, but any product
-- with a cost ratio above 40% is eating into margin.
-- RECOMMENDATION: Flag high cost-ratio products for supplier
-- renegotiation or repricing — small cost gains scale across thousands
-- of orders into meaningful profit improvement.


-- ================================================================
--  FINAL CONCLUSION
-- ================================================================
--
--  KEY FINDINGS
--  ------------
--  1. Chocolate division drives ~95% of profit at a ~67% margin.
--  2. Profit is highly concentrated in 4-5 Wonka Bar products.
--  3. The "Other" division is structurally weak (~45% margin).
--  4. Best sellers are also the most profitable (a healthy sign).
--  5. Pacific/Atlantic regions lead; Gulf region underperforms.
--  6. Pricing is generally healthy across the product range.
--
--  STRATEGIC RECOMMENDATIONS
--  -------------------------
--  1. Protect the Wonka Bar bestsellers (the profit engine).
--  2. Review or discontinue the lowest-contributing products.
--  3. Fix the "Other" division's low margin.
--  4. Reduce over-dependency risk by diversifying the product base.
--  5. Grow the underperforming Gulf region.
--  6. Reprice high cost-ratio products.
--
--  This analysis turns raw sales data into clear, actionable business
--  decisions for pricing, product, and regional strategy.
-- ================================================================
