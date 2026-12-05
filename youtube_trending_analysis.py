import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv('youtube_trending_sample.csv',parse_dates=['trending_date','publish_date'])
df['tags']=df.tags.fillna(''); df['channel_title']=df.channel_title.fillna('Unknown channel')
positive=['amazing','best','love','happy','great','inspiring','beautiful','win','success','fun']
negative=['worst','sad','angry','fail','bad','hate','problem','shocking','crisis','loss']
def sentiment(text):
 s=str(text).lower(); p=sum(w in s for w in positive); n=sum(w in s for w in negative)
 return 'Positive' if p>n else ('Negative' if n>p else 'Neutral')
df['sentiment']=(df.title+' '+df.tags).apply(sentiment)
df['trending_duration_days']=df.groupby(['country_code','video_id']).trending_date.transform('nunique')
df['engagement_pct']=np.where(df.views>0,(df.likes+df.comment_count)/df.views*100,0)
print(df.groupby('category').views.mean().sort_values(ascending=False))
print(df.groupby('country').views.sum().sort_values(ascending=False))
print(df.sentiment.value_counts())
print('Average duration:',df.drop_duplicates(['country_code','video_id']).trending_duration_days.mean())
for col,agg,title in [('category','mean','Average Views by Category'),('country','sum','Total Views by Country')]:
 s=df.groupby(col).views.agg(agg).sort_values(ascending=False); s.plot(kind='bar',title=title,figsize=(9,4)); plt.tight_layout(); plt.savefig(title.lower().replace(' ','_')+'.png'); plt.close()
df.sentiment.value_counts().plot(kind='bar',title='Title and Tag Sentiment'); plt.tight_layout(); plt.savefig('sentiment_distribution.png'); plt.close()
df.groupby('trending_date').views.sum().plot(figsize=(10,4),title='Daily Trending Views'); plt.tight_layout(); plt.savefig('daily_views_trend.png'); plt.close()
