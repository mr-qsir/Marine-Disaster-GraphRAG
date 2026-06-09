"""dj URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from app01 import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    # www.xxx.com/index/ ->函数
    path('', views.index),  # 主界面
    path('index/', views.index),  # 主界面
    path('QA/', views.QA),  # 问答系统初始界面
    path('QA/ajax/', views.QA_ajax),  # 问答系统后台处理
    path('Graph1/', views.graph_1),  # 图谱展示界面
    path('Graph1/graph.html', views.graph_2),  # 图谱展示界面
    path('Graph1/graph2.html', views.graph_3),  # 图谱展示界面
    path('Graph1/ajax/', views.Graph1_ajax),  # 图谱展示界面后台处理
    path('user/add/', views.user_add),  # 输入输出案例
]
