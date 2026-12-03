##Content-based filtering not collaborative filtering 
# import streamlit as st
# import pickle as pkl
# import pandas as pd
# def recommend(movies):
#     index = movies[movies['title'] == movies].index[0]
#     distances = sorted(list(enumerate(similarity[index])),reverse=True,key = lambda x: x[1])
#     recommender =[]
#     for i in distances[1:6]:
#         recommender.append(movies.iloc[i[0]].title)
#     return recommender
# similarity = pkl.load(open('similarity.pkl' , 'rb'))
# movies_dict = pkl.load(open('movie_dict.pkl' , 'rb'))
# movies_list = pd.DataFrame(movies_dict)
# option = st.selectbox(
#     "Search",
#     (movies_list['title'].values),
# )
# if st.button('Recommend') : 
#     recommendation= recommend(option)
#     for i in recommendation: 
#         st.write(i)

#button

import streamlit as st
import pickle as pkl
import pandas as pd

similarity = pkl.load(open('similarity.pkl', 'rb'))
movies_dict = pkl.load(open('movie_dict.pkl', 'rb'))
##Problem in search so converted it to Dataframe using pandas and then searching
movies_list = pd.DataFrame(movies_dict)

import requests

headers = {
    "accept": "application/json",
    "Authorization" : f"Bearer{st.secrets['TMDB_ACCESS_TOKEN']}"
}

def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?language=en-US"
    response = requests.get(url, headers=headers)
    data = response.json()
    return "https://image.tmdb.org/t/p/w500"+data['poster_path']
def recommend(movie):
    index = movies_list[movies_list['title'] == movie].index[0]
    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )
    recommender = []
    recommended_movies_poster=[]
    for i in distances[1:6]:
        movie_id =movies_list.iloc[i[0]].movie_id
        recommender.append(movies_list.iloc[i[0]].title)
        #fetch poster with api 
        poster_url = fetch_poster(movie_id)
        recommended_movies_poster.append(poster_url)
    return recommender,recommended_movies_poster
#Poster PATH ERROR


option = st.selectbox(
    "Search",
    movies_list['title'].values
)


if st.button('Recommend'):
    name,poster = recommend(option)
    col1,col2,col3,col4,col5 = st.columns(5) 
    with col1 :
        st.text(name[0])
        st.image(poster[0])
    with col2 :
        st.text(name[1])
        st.image(poster[1])

    with col3 :
        st.text(name[2])
        st.image(poster[2])
    with col4 :
            st.text(name[3])
            st.image(poster[3])
    with col5 :
        st.text(name[4])
        st.image(poster[4])

