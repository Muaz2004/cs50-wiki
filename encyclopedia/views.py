from django.shortcuts import render
from .util import get_entry 
from .util import list_entries 

from django.http import HttpResponse
import markdown2 
from django.shortcuts import HttpResponseRedirect
from django.urls import reverse
import os
import random

# Create your views here.
def index(request):
     #return render(request,"encyclopedia/index.html")
     entries=list_entries()
     return render(request,"encyclopedia/index.html",{
        "entry":entries
    })

   



def display(request, title):
    content = get_entry(title)
    
    if content:
        # Convert the Markdown content to HTML
        content_html = markdown2.markdown(content)
        
        return render(request, "encyclopedia/entry.html", {
            "title": title, 
            "content": content_html  # Pass the converted HTML content
        })
    else:
        return HttpResponse("Page not found")
    
def search(request):
    if request.method == "POST":
        query = request.POST.get('search', '').strip().lower()
        entries = list_entries()
        
        # Check if the query matches exactly any entry
        for entry in entries:
            if entry.lower() == query:
                return HttpResponseRedirect(reverse('display', args=[entry]))
        
        # If no exact match, search for entries containing the query as a substring   
        search_results = [entry for entry in entries if query in entry.lower()]

        if search_results:
            return render(request, "encyclopedia/search_result.html", {
                "query": query,
                "search_results": search_results
            })
        else:
            return HttpResponse("No results found")


def create(request):
    if request.method=="POST":
        title = request.POST.get('title')  # Extract the 'title' field from the form
        content = request.POST.get('content')  # Extract the 'notes' field from the form (this holds the content)

        if os.path.exists(f"entries/{title}.md"):
            return HttpResponse("the file already exist")
        else:
            with open(f"entries/{title}.md","w") as file:
                file.write(content)
            file.close()
            return HttpResponseRedirect(reverse('display',args=[title]))
    return render(request, 'encyclopedia/new_page.html')


def edit(request, title):
    if request.method == "GET":
        try:
            with open(f"entries/{title}.md", "r") as file:
                content = file.read()  # Read the content of the file
            return render(request, 'encyclopedia/edit.html', {"title": title, "content": content})
        except FileNotFoundError:
            return HttpResponse("Page not found") 

    if request.method == "POST":
        content = request.POST.get('content')  
        if os.path.exists(f"entries/{title}.md"):
            with open(f"entries/{title}.md", "w") as file:
                file.write(content)  
            return HttpResponseRedirect(reverse('display', args=[title]))  # Redirect back to the entry page
        else:
            return HttpResponse("Page not found")  # Handle if the file does not exist
    


def random_page(request):
    entries=list_entries()
    ran=random.choice(entries)
    return HttpResponseRedirect(reverse('display',args=[ran]))





   




    




