

def paginate(
    df,
    page: int,
    size: int 
):

    start = (page - 1) * size

    end = start + size

    records = df.iloc[start:end]
    total = len(df)
    total_pages = (total + size - 1) // size

    return {
        "page": page,
        "size": size,
        "total": len(df),
        "total_pages":
            (len(df) + size - 1) // size,
        "has_next": page < total_pages,
        "data":
            records.to_dict(
                orient="records"
            )
    }