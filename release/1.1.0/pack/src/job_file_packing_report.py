def file_packing_report(view):
    period = view.period
    history = view.history
    params = view.params
    templates = view.path('payload.templates')
    
    # Group history by entity and kind
    counts = {}
    for row in history:
        entity = row['entity']
        kind = row['kind']
        state = row['state']
        status = row['status']
        actions = row.get('actions', [])
        money = row.get('money', {})
        if kind == 'delivery':
            delivery_day = entity.split('_')[0]  # Assume entity includes day prefix like 'tue_...'
        else:
            delivery_day = None
        key = (delivery_day, state, status)
        counts[key] = counts.get(key, 0) + 1
    
    # Initialize counts per delivery day
    day_counts = {'tue': {'boxes': 0, 'skips': 0, 'pauses': 0, 'cancels': 0, 'swaps': 0},
                  'thu': {'boxes': 0, 'skips': 0, 'pauses': 0, 'cancels': 0, 'swaps': 0},
                  'sat': {'boxes': 0, 'skips': 0, 'pauses': 0, 'cancels': 0, 'swaps': 0}}
    for (delivery_day, state, status), cnt in counts.items():
        if delivery_day not in day_counts:
            continue
        if state == 'active' and status == 'normal':
            day_counts[delivery_day]['boxes'] += cnt
        if 'skip' in status:
            day_counts[delivery_day]['skips'] += cnt
        if 'pause' in status:
            day_counts[delivery_day]['pauses'] += cnt
        if 'cancel' in status:
            day_counts[delivery_day]['cancels'] += cnt
        if 'swap' in status:
            day_counts[delivery_day]['swaps'] += cnt
    
    # Build summary
    lines = []
    for day in ['tue', 'thu', 'sat']:
        d = day_counts[day]
        lines.append(f"{day.capitalize()}: {d['boxes']} boxes, {d['skips']} skips, {d['pauses']} pauses, {d['cancels']} cancellations, {d['swaps']} swaps")
    summary = '; '.join(lines)
    
    # Render template
    text = view.render('packing_report_summary', period=period, summary=summary,
                       tue_boxes=day_counts['tue']['boxes'], tue_skips=day_counts['tue']['skips'],
                       tue_pauses=day_counts['tue']['pauses'], tue_cancels=day_counts['tue']['cancels'],
                       tue_swaps=day_counts['tue']['swaps'],
                       thu_boxes=day_counts['thu']['boxes'], thu_skips=day_counts['thu']['skips'],
                       thu_pauses=day_counts['thu']['pauses'], thu_cancels=day_counts['thu']['cancels'],
                       thu_swaps=day_counts['thu']['swaps'],
                       sat_boxes=day_counts['sat']['boxes'], sat_skips=day_counts['sat']['skips'],
                       sat_pauses=day_counts['sat']['pauses'], sat_cancels=day_counts['sat']['cancels'],
                       sat_swaps=day_counts['sat']['swaps'])
    
    return {
        'effects': [{'effect': 'file_report', 'args': {'body': text}}],
        'summary': summary
    }