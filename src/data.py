import numpy as np
import pandas as pd

def generate_email_data(n=500, seed=42):
    rng = np.random.default_rng(seed)

    dates = pd.date_range('2022-01-01', '2023-12-31', freq='D')
    dates = dates[rng.choice(len(dates), n, replace=True)]
    dates = dates.sort_values()

    campaign_types = ['Newsletter', 'Promotional', 'Welcome', 'Abandoned Cart', 'Re-engagement', 'Product Launch', 'Event Invitation']
    benchmark_metrics = {
        'Newsletter': {'open_rate': 0.213, 'click_rate': 0.026, 'revenue_per_email': 0.05},
        'Promotional': {'open_rate': 0.141, 'click_rate': 0.020, 'revenue_per_email': 0.18},
        'Welcome': {'open_rate': 0.686, 'click_rate': 0.143, 'revenue_per_email': 1.00},
        'Abandoned Cart': {'open_rate': 0.405, 'click_rate': 0.035, 'revenue_per_email': 0.30},
        'Re-engagement': {'open_rate': 0.120, 'click_rate': 0.012, 'revenue_per_email': 0.03},
        'Product Launch': {'open_rate': 0.280, 'click_rate': 0.040, 'revenue_per_email': 0.25},
        'Event Invitation': {'open_rate': 0.260, 'click_rate': 0.035, 'revenue_per_email': 0.15}
    }

    companies = ['TechFlow Inc', 'StyleHub Fashion', 'FreshMart Groceries', 'CloudPeak Software',
                 'ElectroMax Electronics', 'VitaHealth Wellness', 'ByteSync Solutions', 'NutriLife Foods',
                 'DesignStudio Pro', 'QuickShop Retail', 'SecureVault Finance', 'GreenEnergy Co']

    types = rng.choice(campaign_types, n)
    companies_list = rng.choice(companies, n)
    names = [f"{companies_list[i]}_{types[i].replace(' ', '_')}" for i in range(n)]

    # Realistic send counts: 5k to 100k depending on campaign type
    send_counts = rng.integers(5000, 100001, n)

    open_rates = []
    click_rates = []
    revenue = []
    unsubscribe_rates = []
    bounce_rates = []

    for i, camp_type in enumerate(types):
        metrics = benchmark_metrics[camp_type]

        # Add some variation around the benchmark (±10%)
        base_open = metrics['open_rate']
        base_click = metrics['click_rate']
        base_revenue = metrics['revenue_per_email']

        open_rate = np.clip(base_open * rng.uniform(0.9, 1.1), 0.05, 0.75)
        click_rate = np.clip(base_click * rng.uniform(0.8, 1.2), 0.005, 0.20)

        # Unsubscribe rates: 0.1-0.5% typical
        unsub_rate = np.clip(rng.normal(0.003, 0.001), 0.0005, 0.005)
        # Bounce rates: 0.5-3% typical
        bounce_rate = np.clip(rng.normal(0.015, 0.008), 0.005, 0.03)

        # Revenue: base_revenue per email sent, with some variation
        revenue_val = (send_counts[i] * base_revenue * rng.uniform(0.8, 1.3)).round(2)

        open_rates.append(open_rate)
        click_rates.append(click_rate)
        unsubscribe_rates.append(unsub_rate)
        bounce_rates.append(bounce_rate)
        revenue.append(revenue_val)

    subject_templates = {
        'Newsletter': ['Weekly Digest: Top Stories This Week', 'Your Latest Updates', 'This Week in Tech',
                      'What\'s New in Your Feed', 'Your Monthly Roundup', 'Industry Insights You Need'],
        'Promotional': ['Limited Time: 30% Off Today', 'Flash Sale Starts Now', 'Don\'t Miss This Deal',
                       'Exclusive Offer Just for You', 'Last Chance to Save Big', 'Special Promotion'],
        'Welcome': ['Welcome to the Family!', 'Your First Exclusive Offer Inside', 'Get Started with 20% Off',
                   'Welcome Aboard - Here\'s Your Gift', 'Let\'s Get You Started', 'Welcome!'],
        'Abandoned Cart': ['Your Items Are Waiting', 'Complete Your Purchase', 'Don\'t Forget About These',
                          'Your Cart is About to Expire', 'These Items Won\'t Last Long', 'Ready to Checkout?'],
        'Re-engagement': ['We Miss You - Come Back', 'Your Account: What You\'ve Missed', 'We\'ve Made Some Great Changes',
                         'Come Back for Exclusive Offers', 'Reactivate and Save', 'We Want You Back'],
        'Product Launch': ['Introducing: Brand New Product', 'You Asked, We Delivered', 'Now Available: [Product Name]',
                          'First Look: New Launch', 'Here\'s What\'s New', 'Product Launch Announcement'],
        'Event Invitation': ['You\'re Invited to Our Event', 'Save Your Seat', 'Join Us for an Exclusive Event',
                            'Event Invitation Inside', 'Mark Your Calendar', 'Special Event Coming Up']
    }

    subjects = []
    for i, camp_type in enumerate(types):
        subject = rng.choice(subject_templates[camp_type])
        subjects.append(subject)

    df = pd.DataFrame({
        'campaign_id': range(1, n+1),
        'name': names,
        'date': dates,
        'type': types,
        'subject_line': subjects,
        'send_count': send_counts,
        'open_rate': open_rates,
        'click_rate': click_rates,
        'unsubscribe_rate': unsubscribe_rates,
        'bounce_rate': bounce_rates,
        'revenue_generated': revenue
    })

    return df
