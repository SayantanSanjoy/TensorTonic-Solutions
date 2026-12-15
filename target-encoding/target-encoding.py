def target_encoding(categories: list, targets: list) -> list:
    total={}
    count={}

    for cat,target in zip(categories,targets):
        
        if cat not in total:
            total[cat]=0
            count[cat]=0
        total[cat]+=target
        count[cat]+=1
    encoding={}

    for cat in total:
        encoding[cat]=total[cat]/count[cat]

    result=[encoding[cat] for cat in categories]

    return result
    pass