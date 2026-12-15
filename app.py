import streamlit as st
import pickle
import joblib
import pandas as pd
import sklearn
import nltk

st.title("Movie Recommendation System")

with open("Movie.pickel", 'rb') as M:
    Movies=pickle.load(M)

similarities=joblib.load("Similarity.joblib")

Movie=Movies

def recommend(Movie_name):

    movie_index=Movie[Movie['title']==Movie_name].index[0]

    recommendations=similarities[movie_index]

    movie_list=sorted(enumerate(recommendations),reverse=True,key=lambda x:x[1])[1:6]
    recommended_movies=[]

    for i in movie_list:
        recommended_movies.append(Movie.iloc[i[0]]['title'])

    return recommended_movies

Movie_name=st.selectbox("Enter the Movie Name",Movie['title'].values)

if st.button("Recommend"):
    r=recommend(Movie_name)
    st.write("The Recommended Movies are :")

    for i in r:
        st.write(i)

