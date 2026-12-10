-- FSI Mini Project 01 | SQL 분석 쿼리
USE fsi_db;

-- 셀 12 - 전국 연도별 5대 범죄 발생 추세 분석
SELECT
    year,
    population,
    five_crime_total,
    five_crime_rate,
    crime_rate_growth
FROM crime_national
ORDER BY year;

-- 셀 13 - 전국 연도별 범죄 유형별 발생 건수 분석
SELECT
    year,
    murder,
    robbery,
    sexual_crime,
    theft,
    violence
FROM crime_national
ORDER BY year;

-- 셀 14 - 2018년 대비 2025년 범죄 발생 건수 및 범죄율 변화
SELECT
    a.five_crime_total AS crime_2018,
    b.five_crime_total AS crime_2025,

    ROUND(
        (b.five_crime_total - a.five_crime_total)
        / a.five_crime_total * 100, 2
    ) AS crime_change_pct,

    ROUND(
        (b.five_crime_rate - a.five_crime_rate)
        / a.five_crime_rate * 100, 2
    ) AS rate_change_pct

FROM crime_national a
JOIN crime_national b
    ON b.year = 2025
WHERE a.year = 2018;

-- 셀 15 - 2025년 광역자치단체별 5대 범죄 발생 건수 비교
SELECT
    province,
    population,
    five_crime_total
FROM crime_province_five
ORDER BY five_crime_total DESC;

-- 셀 16 - 광역자치단체별 인구 10만 명당 5대 범죄율 비교
SELECT
    province,
    population,
    five_crime_total,
    five_crime_rate
FROM crime_province_five
ORDER BY five_crime_rate DESC;

-- 셀 17 - 광역자치단체별 범죄 유형별 발생률 비교
SELECT
    province,
    murder_rate,
    robbery_rate,
    sexual_crime_rate,
    theft_rate,
    violence_rate
FROM crime_province_five
ORDER BY province;

-- 셀 18 - 광역자치단체별 강력범죄 발생률 분석
SELECT
    province,
    SUM(crime_count) AS violent_crime_count,
    MAX(population) AS population,

    ROUND(
        SUM(crime_count) / MAX(population) * 100000, 2
    ) AS violent_crime_rate

FROM crime_province
WHERE crime_category = '강력범죄'

GROUP BY province
ORDER BY violent_crime_rate DESC;

-- 셀 19 - 2018~2025년 전국 5대 범죄율 기술통계
SELECT
    COUNT(*) AS observations,
    ROUND(AVG(five_crime_rate), 2) AS mean_rate,
    MIN(five_crime_rate) AS min_rate,
    MAX(five_crime_rate) AS max_rate,
    ROUND(STDDEV_POP(five_crime_rate), 2) AS std_rate
FROM crime_national;

-- 셀 20 - 전국 5대 범죄율 최고 및 최저 연도 확인
SELECT
    '최고' AS category,
    year,
    five_crime_total,
    five_crime_rate
FROM crime_national
WHERE five_crime_rate = (
    SELECT MAX(five_crime_rate)
    FROM crime_national
)

UNION ALL

SELECT
    '최저' AS category,
    year,
    five_crime_total,
    five_crime_rate
FROM crime_national
WHERE five_crime_rate = (
    SELECT MIN(five_crime_rate)
    FROM crime_national
);

-- 셀 21 - 연도별 5대 범죄 유형별 발생 비중 계산
SELECT
    year,

    ROUND(murder / five_crime_total * 100, 2)
        AS murder_pct,

    ROUND(robbery / five_crime_total * 100, 2)
        AS robbery_pct,

    ROUND(sexual_crime / five_crime_total * 100, 2)
        AS sexual_crime_pct,

    ROUND(theft / five_crime_total * 100, 2)
        AS theft_pct,

    ROUND(violence / five_crime_total * 100, 2)
        AS violence_pct

FROM crime_national
ORDER BY year;

-- 셀 32 - MariaDB Reality Index 저장 결과 확인
SELECT *
FROM reality_index
ORDER BY year;
