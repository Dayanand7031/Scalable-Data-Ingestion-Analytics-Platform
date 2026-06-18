from sqlalchemy import text


def get_summary(db):

    query = text("""
        WITH repeat_customers AS (
            SELECT customer_id
            FROM orders
            WHERE status = 'completed'
            GROUP BY customer_id
            HAVING COUNT(*) > 1
        )

        SELECT
            (
                SELECT COUNT(*)
                FROM orders
                WHERE status = 'completed'
            ) AS total_orders,

            (
                SELECT COALESCE(
                    SUM(amount),
                    0
                )
                FROM orders
                WHERE status = 'completed'
            ) AS total_revenue,

            (
                SELECT COALESCE(
                    SUM(refund_amount),
                    0
                )
                FROM refunds
            ) AS total_refunds,

            (
                SELECT AVG(amount)
                FROM orders
                WHERE status = 'completed'
            ) AS average_order_value,

            (
                SELECT COALESCE(
                    SUM(o.amount),
                    0
                )
                FROM orders o
                JOIN repeat_customers rc
                ON rc.customer_id = o.customer_id
                WHERE o.status = 'completed'
            ) AS repeat_customer_revenue
    """)

    result = db.execute(query).mappings().first()

    return {
        "total_orders":
            result["total_orders"],

        "total_revenue":
            float(result["total_revenue"]),

        "total_refunds":
            float(result["total_refunds"]),

        "net_revenue":
            float(result["total_revenue"])
            -
            float(result["total_refunds"]),

        "average_order_value":
            round(
                float(
                    result["average_order_value"]
                ),
                2
            ),

        "repeat_customer_revenue":
            float(
                result[
                    "repeat_customer_revenue"
                ]
            )
    }


from sqlalchemy import text


def get_revenue_trends(db):

    query = text("""
        SELECT
            TO_CHAR(
                created_at,
                'YYYY-MM'
            ) AS month,

            ROUND(
                SUM(amount)::numeric,
                2
            ) AS revenue

        FROM orders

        WHERE status = 'completed'

        GROUP BY month

        ORDER BY month
    """)

    result = db.execute(
        query
    ).mappings().all()

    return [
        {
            "month": row["month"],
            "revenue": float(
                row["revenue"]
            )
        }
        for row in result
    ]


def get_top_customers(
    db,
    limit: int = 10
):

    # query = text("""
    #     SELECT
    #         c.id,
    #         c.name,

    #         ROUND(
    #             SUM(o.amount)::numeric,
    #             2
    #         ) AS total_spend

    #     FROM customers c

    #     JOIN orders o
    #     ON o.customer_id = c.id

    #     WHERE o.status = 'completed'

    #     GROUP BY
    #         c.id,
    #         c.name

    #     ORDER BY total_spend DESC

    #     LIMIT :limit
    # """)
    query=text("""
        SELECT
            c.id,
            c.name,
            x.total_spend

        FROM customers c

        JOIN (
            SELECT
                customer_id,
                SUM(amount) AS total_spend
            FROM orders
            WHERE status='completed'
            GROUP BY customer_id
        ) x

        ON c.id = x.customer_id

        ORDER BY x.total_spend DESC

        LIMIT :limit;
    """
    )

    result = db.execute(
        query,
        {
            "limit": limit
        }
    ).mappings().all()

    return [
        {
            "customer_id": row["id"],
            "name": row["name"],
            "total_spend": float(
                row["total_spend"]
            )
        }
        for row in result
    ]