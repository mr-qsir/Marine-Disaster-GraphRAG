# Create your views here.
import json
from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from app01 import QAsystemData, Graph_create, Graph_renovate

Graph_create.graphCreate()


def index(request):
    print(request.method)
    print(request.GET)
    # 默认去当前app目录下寻找index.html
    # (根据app的注册顺序，逐一去templates里找)
    return render(request, "index.html")


@csrf_exempt  # 免除csrf请求
def QA(request):
    print(request.method)
    print(request.POST)
    # data_dict = {"status": True, 'data': [11, 22, 33, 44]}
    # json_string = json.dumps(data_dict)
    # 默认去当前app目录下寻找index.html
    # (根据app的注册顺序，逐一去templates里找)
    return render(request, 'QA.html')
    # return JsonResponse(data_dict)


@csrf_exempt  # 免除csrf请求
def QA_ajax(request):
    print(request.method)
    print(request.POST)
    question = request.POST.get("tt1")
    answer, question, relevance = QAsystemData.QAtrain(question)
    data_dict = {"status": True, 'data': [answer, question, relevance]}
    print(answer)
    print(question)
    print(relevance)
    return JsonResponse(data_dict)


@csrf_exempt  # 免除csrf请求
def Graph1_ajax(request):
    print(request.method)
    print(request.POST)
    question = request.POST.get("tt1")
    choice = 1
    answer, species = QAsystemData.QAtrain_graph(question)
    if answer == 1 and (species == 'na' or species == 'nb' or species == 'nc'):
        choice = 0
        Graph_renovate.graphRenovate(question, species)
    data_dict = {"status": True, 'data': [answer, choice]}
    print(answer, question, species, choice)
    return JsonResponse(data_dict)


def graph_1(request):
    print(request.method)
    print(request.GET)
    return render(request, 'graph_show.html')


def graph_2(request):
    return render(request, 'graph.html')


def graph_3(request):
    return render(request, 'graph2.html')


def user_add(request):
    return HttpResponse("添加列表")
