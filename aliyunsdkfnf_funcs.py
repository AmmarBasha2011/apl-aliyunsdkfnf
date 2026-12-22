"""مولّد تلقائياً — مكتبة aliyunsdkfnf لـ APL.

مكتبة aliyunsdkfnf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aliyunsdkfnf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIYUNSDKFNF_FUNCS = {
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_جلب_بيلود": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.get_Payload",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_جلب_ديسكريبتيون": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.get_Description",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_جلب_ستشيدول_اسم": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.get_ScheduleName",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_جلب_سيجناتور_فيرسيون": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.get_SignatureVersion",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_جلب_كرون_يكسبريسيون": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.get_CronExpression",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_جلب_ينابل": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.get_Enable",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_ضبط_بيلود": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.set_Payload",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_ضبط_ديسكريبتيون": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.set_Description",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_ضبط_ستشيدول_اسم": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.set_ScheduleName",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_ضبط_سيجناتور_فيرسيون": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.set_SignatureVersion",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_ضبط_كرون_يكسبريسيون": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.set_CronExpression",
    "مكتبة_ريكويست_ف_20190315_إنشاء_ستشيدول_ريكويست_إنشاء_ستشيدول_ريكويست_ضبط_ينابل": "aliyunsdkfnf.request.v20190315.CreateScheduleRequest.CreateScheduleRequest.set_Enable",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_جلب_اسم": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.get_Name",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_جلب_ديسكريبتيون": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.get_Description",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_جلب_ديفينيتيون": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.get_Definition",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_جلب_رول_ارن": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.get_RoleArn",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_جلب_نوع": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.get_Type",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_جلب_يكستيرنال_ستوراج_لوكاتيون": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.get_ExternalStorageLocation",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_جلب_يكسيكوتيون_نمط": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.get_ExecutionMode",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_ضبط_اسم": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.set_Name",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_ضبط_ديسكريبتيون": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.set_Description",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_ضبط_ديفينيتيون": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.set_Definition",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_ضبط_رول_ارن": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.set_RoleArn",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_ضبط_نوع": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.set_Type",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_ضبط_يكستيرنال_ستوراج_لوكاتيون": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.set_ExternalStorageLocation",
    "مكتبة_ريكويست_ف_20190315_إنشاء_فلو_ريكويست_إنشاء_فلو_ريكويست_ضبط_يكسيكوتيون_نمط": "aliyunsdkfnf.request.v20190315.CreateFlowRequest.CreateFlowRequest.set_ExecutionMode",
    "مكتبة_ريكويست_ف_20190315_إيقاف_يكسيكوتيون_ريكويست_إيقاف_يكسيكوتيون_ريكويست": "aliyunsdkfnf.request.v20190315.StopExecutionRequest.StopExecutionRequest",
    "مكتبة_ريكويست_ف_20190315_إيقاف_يكسيكوتيون_ريكويست_إيقاف_يكسيكوتيون_ريكويست_جلب_خطأ": "aliyunsdkfnf.request.v20190315.StopExecutionRequest.StopExecutionRequest.get_Error",
    "مكتبة_ريكويست_ف_20190315_إيقاف_يكسيكوتيون_ريكويست_إيقاف_يكسيكوتيون_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.StopExecutionRequest.StopExecutionRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_إيقاف_يكسيكوتيون_ريكويست_إيقاف_يكسيكوتيون_ريكويست_جلب_كاوس": "aliyunsdkfnf.request.v20190315.StopExecutionRequest.StopExecutionRequest.get_Cause",
    "مكتبة_ريكويست_ف_20190315_إيقاف_يكسيكوتيون_ريكويست_إيقاف_يكسيكوتيون_ريكويست_جلب_يكسيكوتيون_اسم": "aliyunsdkfnf.request.v20190315.StopExecutionRequest.StopExecutionRequest.get_ExecutionName",
    "مكتبة_ريكويست_ف_20190315_إيقاف_يكسيكوتيون_ريكويست_إيقاف_يكسيكوتيون_ريكويست_ضبط_خطأ": "aliyunsdkfnf.request.v20190315.StopExecutionRequest.StopExecutionRequest.set_Error",
    "مكتبة_ريكويست_ف_20190315_إيقاف_يكسيكوتيون_ريكويست_إيقاف_يكسيكوتيون_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.StopExecutionRequest.StopExecutionRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_إيقاف_يكسيكوتيون_ريكويست_إيقاف_يكسيكوتيون_ريكويست_ضبط_كاوس": "aliyunsdkfnf.request.v20190315.StopExecutionRequest.StopExecutionRequest.set_Cause",
    "مكتبة_ريكويست_ف_20190315_إيقاف_يكسيكوتيون_ريكويست_إيقاف_يكسيكوتيون_ريكويست_ضبط_يكسيكوتيون_اسم": "aliyunsdkfnf.request.v20190315.StopExecutionRequest.StopExecutionRequest.set_ExecutionName",
    "مكتبة_ريكويست_ف_20190315_احذف_ستشيدول_ريكويست_احذف_ستشيدول_ريكويست": "aliyunsdkfnf.request.v20190315.DeleteScheduleRequest.DeleteScheduleRequest",
    "مكتبة_ريكويست_ف_20190315_احذف_ستشيدول_ريكويست_احذف_ستشيدول_ريكويست_جلب_ستشيدول_اسم": "aliyunsdkfnf.request.v20190315.DeleteScheduleRequest.DeleteScheduleRequest.get_ScheduleName",
    "مكتبة_ريكويست_ف_20190315_احذف_ستشيدول_ريكويست_احذف_ستشيدول_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.DeleteScheduleRequest.DeleteScheduleRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_احذف_ستشيدول_ريكويست_احذف_ستشيدول_ريكويست_ضبط_ستشيدول_اسم": "aliyunsdkfnf.request.v20190315.DeleteScheduleRequest.DeleteScheduleRequest.set_ScheduleName",
    "مكتبة_ريكويست_ف_20190315_احذف_ستشيدول_ريكويست_احذف_ستشيدول_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.DeleteScheduleRequest.DeleteScheduleRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_احذف_فلو_ريكويست_احذف_فلو_ريكويست": "aliyunsdkfnf.request.v20190315.DeleteFlowRequest.DeleteFlowRequest",
    "مكتبة_ريكويست_ف_20190315_احذف_فلو_ريكويست_احذف_فلو_ريكويست_جلب_اسم": "aliyunsdkfnf.request.v20190315.DeleteFlowRequest.DeleteFlowRequest.get_Name",
    "مكتبة_ريكويست_ف_20190315_احذف_فلو_ريكويست_احذف_فلو_ريكويست_ضبط_اسم": "aliyunsdkfnf.request.v20190315.DeleteFlowRequest.DeleteFlowRequest.set_Name",
    "مكتبة_ريكويست_ف_20190315_بدء_تزامن_يكسيكوتيون_ريكويست_بدء_تزامن_يكسيكوتيون_ريكويست": "aliyunsdkfnf.request.v20190315.StartSyncExecutionRequest.StartSyncExecutionRequest",
    "مكتبة_ريكويست_ف_20190315_بدء_تزامن_يكسيكوتيون_ريكويست_بدء_تزامن_يكسيكوتيون_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.StartSyncExecutionRequest.StartSyncExecutionRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_بدء_تزامن_يكسيكوتيون_ريكويست_بدء_تزامن_يكسيكوتيون_ريكويست_جلب_يكسيكوتيون_اسم": "aliyunsdkfnf.request.v20190315.StartSyncExecutionRequest.StartSyncExecutionRequest.get_ExecutionName",
    "مكتبة_ريكويست_ف_20190315_بدء_تزامن_يكسيكوتيون_ريكويست_بدء_تزامن_يكسيكوتيون_ريكويست_جلب_ينبوت": "aliyunsdkfnf.request.v20190315.StartSyncExecutionRequest.StartSyncExecutionRequest.get_Input",
    "مكتبة_ريكويست_ف_20190315_بدء_تزامن_يكسيكوتيون_ريكويست_بدء_تزامن_يكسيكوتيون_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.StartSyncExecutionRequest.StartSyncExecutionRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_بدء_تزامن_يكسيكوتيون_ريكويست_بدء_تزامن_يكسيكوتيون_ريكويست_ضبط_يكسيكوتيون_اسم": "aliyunsdkfnf.request.v20190315.StartSyncExecutionRequest.StartSyncExecutionRequest.set_ExecutionName",
    "مكتبة_ريكويست_ف_20190315_بدء_تزامن_يكسيكوتيون_ريكويست_بدء_تزامن_يكسيكوتيون_ريكويست_ضبط_ينبوت": "aliyunsdkfnf.request.v20190315.StartSyncExecutionRequest.StartSyncExecutionRequest.set_Input",
    "مكتبة_ريكويست_ف_20190315_بدء_يكسيكوتيون_ريكويست_بدء_يكسيكوتيون_ريكويست": "aliyunsdkfnf.request.v20190315.StartExecutionRequest.StartExecutionRequest",
    "مكتبة_ريكويست_ف_20190315_بدء_يكسيكوتيون_ريكويست_بدء_يكسيكوتيون_ريكويست_جلب_رد_نداء_فن_F_تاسك_توكين": "aliyunsdkfnf.request.v20190315.StartExecutionRequest.StartExecutionRequest.get_CallbackFnFTaskToken",
    "مكتبة_ريكويست_ف_20190315_بدء_يكسيكوتيون_ريكويست_بدء_يكسيكوتيون_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.StartExecutionRequest.StartExecutionRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_بدء_يكسيكوتيون_ريكويست_بدء_يكسيكوتيون_ريكويست_جلب_يكسيكوتيون_اسم": "aliyunsdkfnf.request.v20190315.StartExecutionRequest.StartExecutionRequest.get_ExecutionName",
    "مكتبة_ريكويست_ف_20190315_بدء_يكسيكوتيون_ريكويست_بدء_يكسيكوتيون_ريكويست_جلب_ينبوت": "aliyunsdkfnf.request.v20190315.StartExecutionRequest.StartExecutionRequest.get_Input",
    "مكتبة_ريكويست_ف_20190315_بدء_يكسيكوتيون_ريكويست_بدء_يكسيكوتيون_ريكويست_ضبط_رد_نداء_فن_F_تاسك_توكين": "aliyunsdkfnf.request.v20190315.StartExecutionRequest.StartExecutionRequest.set_CallbackFnFTaskToken",
    "مكتبة_ريكويست_ف_20190315_بدء_يكسيكوتيون_ريكويست_بدء_يكسيكوتيون_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.StartExecutionRequest.StartExecutionRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_بدء_يكسيكوتيون_ريكويست_بدء_يكسيكوتيون_ريكويست_ضبط_يكسيكوتيون_اسم": "aliyunsdkfnf.request.v20190315.StartExecutionRequest.StartExecutionRequest.set_ExecutionName",
    "مكتبة_ريكويست_ف_20190315_بدء_يكسيكوتيون_ريكويست_بدء_يكسيكوتيون_ريكويست_ضبط_ينبوت": "aliyunsdkfnf.request.v20190315.StartExecutionRequest.StartExecutionRequest.set_Input",
    "مكتبة_ريكويست_ف_20190315_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_يكسيكوتيون_هيستوري_ريكويست": "aliyunsdkfnf.request.v20190315.GetExecutionHistoryRequest.GetExecutionHistoryRequest",
    "مكتبة_ريكويست_ف_20190315_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_التالي_توكين": "aliyunsdkfnf.request.v20190315.GetExecutionHistoryRequest.GetExecutionHistoryRequest.get_NextToken",
    "مكتبة_ريكويست_ف_20190315_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_حد": "aliyunsdkfnf.request.v20190315.GetExecutionHistoryRequest.GetExecutionHistoryRequest.get_Limit",
    "مكتبة_ريكويست_ف_20190315_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.GetExecutionHistoryRequest.GetExecutionHistoryRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_يكسيكوتيون_اسم": "aliyunsdkfnf.request.v20190315.GetExecutionHistoryRequest.GetExecutionHistoryRequest.get_ExecutionName",
    "مكتبة_ريكويست_ف_20190315_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_يكسيكوتيون_هيستوري_ريكويست_ضبط_التالي_توكين": "aliyunsdkfnf.request.v20190315.GetExecutionHistoryRequest.GetExecutionHistoryRequest.set_NextToken",
    "مكتبة_ريكويست_ف_20190315_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_يكسيكوتيون_هيستوري_ريكويست_ضبط_حد": "aliyunsdkfnf.request.v20190315.GetExecutionHistoryRequest.GetExecutionHistoryRequest.set_Limit",
    "مكتبة_ريكويست_ف_20190315_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_يكسيكوتيون_هيستوري_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.GetExecutionHistoryRequest.GetExecutionHistoryRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_جلب_يكسيكوتيون_هيستوري_ريكويست_جلب_يكسيكوتيون_هيستوري_ريكويست_ضبط_يكسيكوتيون_اسم": "aliyunsdkfnf.request.v20190315.GetExecutionHistoryRequest.GetExecutionHistoryRequest.set_ExecutionName",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_جلب_بيلود": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.get_Payload",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_جلب_ديسكريبتيون": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.get_Description",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_جلب_ستشيدول_اسم": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.get_ScheduleName",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_جلب_كرون_يكسبريسيون": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.get_CronExpression",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_جلب_ينابل": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.get_Enable",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_ضبط_بيلود": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.set_Payload",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_ضبط_ديسكريبتيون": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.set_Description",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_ضبط_ستشيدول_اسم": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.set_ScheduleName",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_ضبط_كرون_يكسبريسيون": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.set_CronExpression",
    "مكتبة_ريكويست_ف_20190315_حدّث_ستشيدول_ريكويست_حدّث_ستشيدول_ريكويست_ضبط_ينابل": "aliyunsdkfnf.request.v20190315.UpdateScheduleRequest.UpdateScheduleRequest.set_Enable",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست_جلب_اسم": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest.get_Name",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست_جلب_ديسكريبتيون": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest.get_Description",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست_جلب_ديفينيتيون": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest.get_Definition",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست_جلب_رول_ارن": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest.get_RoleArn",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست_جلب_نوع": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest.get_Type",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست_ضبط_اسم": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest.set_Name",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست_ضبط_ديسكريبتيون": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest.set_Description",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست_ضبط_ديفينيتيون": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest.set_Definition",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست_ضبط_رول_ارن": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest.set_RoleArn",
    "مكتبة_ريكويست_ف_20190315_حدّث_فلو_ريكويست_حدّث_فلو_ريكويست_ضبط_نوع": "aliyunsdkfnf.request.v20190315.UpdateFlowRequest.UpdateFlowRequest.set_Type",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_ستشيدول_ريكويست_ديسكريب_ستشيدول_ريكويست": "aliyunsdkfnf.request.v20190315.DescribeScheduleRequest.DescribeScheduleRequest",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_ستشيدول_ريكويست_ديسكريب_ستشيدول_ريكويست_جلب_ستشيدول_اسم": "aliyunsdkfnf.request.v20190315.DescribeScheduleRequest.DescribeScheduleRequest.get_ScheduleName",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_ستشيدول_ريكويست_ديسكريب_ستشيدول_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.DescribeScheduleRequest.DescribeScheduleRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_ستشيدول_ريكويست_ديسكريب_ستشيدول_ريكويست_ضبط_ستشيدول_اسم": "aliyunsdkfnf.request.v20190315.DescribeScheduleRequest.DescribeScheduleRequest.set_ScheduleName",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_ستشيدول_ريكويست_ديسكريب_ستشيدول_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.DescribeScheduleRequest.DescribeScheduleRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_فلو_ريكويست_ديسكريب_فلو_ريكويست": "aliyunsdkfnf.request.v20190315.DescribeFlowRequest.DescribeFlowRequest",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_فلو_ريكويست_ديسكريب_فلو_ريكويست_جلب_اسم": "aliyunsdkfnf.request.v20190315.DescribeFlowRequest.DescribeFlowRequest.get_Name",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_فلو_ريكويست_ديسكريب_فلو_ريكويست_ضبط_اسم": "aliyunsdkfnf.request.v20190315.DescribeFlowRequest.DescribeFlowRequest.set_Name",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_يكسيكوتيون_ريكويست_ديسكريب_يكسيكوتيون_ريكويست": "aliyunsdkfnf.request.v20190315.DescribeExecutionRequest.DescribeExecutionRequest",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_يكسيكوتيون_ريكويست_ديسكريب_يكسيكوتيون_ريكويست_جلب_انتظار_وقت_ثوانٍ": "aliyunsdkfnf.request.v20190315.DescribeExecutionRequest.DescribeExecutionRequest.get_WaitTimeSeconds",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_يكسيكوتيون_ريكويست_ديسكريب_يكسيكوتيون_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.DescribeExecutionRequest.DescribeExecutionRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_يكسيكوتيون_ريكويست_ديسكريب_يكسيكوتيون_ريكويست_جلب_يكسيكوتيون_اسم": "aliyunsdkfnf.request.v20190315.DescribeExecutionRequest.DescribeExecutionRequest.get_ExecutionName",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_يكسيكوتيون_ريكويست_ديسكريب_يكسيكوتيون_ريكويست_ضبط_انتظار_وقت_ثوانٍ": "aliyunsdkfnf.request.v20190315.DescribeExecutionRequest.DescribeExecutionRequest.set_WaitTimeSeconds",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_يكسيكوتيون_ريكويست_ديسكريب_يكسيكوتيون_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.DescribeExecutionRequest.DescribeExecutionRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_ديسكريب_يكسيكوتيون_ريكويست_ديسكريب_يكسيكوتيون_ريكويست_ضبط_يكسيكوتيون_اسم": "aliyunsdkfnf.request.v20190315.DescribeExecutionRequest.DescribeExecutionRequest.set_ExecutionName",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_سوكسيديد_ريكويست_ريبورت_تاسك_سوكسيديد_ريكويست": "aliyunsdkfnf.request.v20190315.ReportTaskSucceededRequest.ReportTaskSucceededRequest",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_سوكسيديد_ريكويست_ريبورت_تاسك_سوكسيديد_ريكويست_جلب_اوتبوت": "aliyunsdkfnf.request.v20190315.ReportTaskSucceededRequest.ReportTaskSucceededRequest.get_Output",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_سوكسيديد_ريكويست_ريبورت_تاسك_سوكسيديد_ريكويست_جلب_تاسك_توكين": "aliyunsdkfnf.request.v20190315.ReportTaskSucceededRequest.ReportTaskSucceededRequest.get_TaskToken",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_سوكسيديد_ريكويست_ريبورت_تاسك_سوكسيديد_ريكويست_ضبط_اوتبوت": "aliyunsdkfnf.request.v20190315.ReportTaskSucceededRequest.ReportTaskSucceededRequest.set_Output",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_سوكسيديد_ريكويست_ريبورت_تاسك_سوكسيديد_ريكويست_ضبط_تاسك_توكين": "aliyunsdkfnf.request.v20190315.ReportTaskSucceededRequest.ReportTaskSucceededRequest.set_TaskToken",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_فيليد_ريكويست_ريبورت_تاسك_فيليد_ريكويست": "aliyunsdkfnf.request.v20190315.ReportTaskFailedRequest.ReportTaskFailedRequest",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_فيليد_ريكويست_ريبورت_تاسك_فيليد_ريكويست_جلب_تاسك_توكين": "aliyunsdkfnf.request.v20190315.ReportTaskFailedRequest.ReportTaskFailedRequest.get_TaskToken",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_فيليد_ريكويست_ريبورت_تاسك_فيليد_ريكويست_جلب_خطأ": "aliyunsdkfnf.request.v20190315.ReportTaskFailedRequest.ReportTaskFailedRequest.get_Error",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_فيليد_ريكويست_ريبورت_تاسك_فيليد_ريكويست_جلب_كاوس": "aliyunsdkfnf.request.v20190315.ReportTaskFailedRequest.ReportTaskFailedRequest.get_Cause",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_فيليد_ريكويست_ريبورت_تاسك_فيليد_ريكويست_ضبط_تاسك_توكين": "aliyunsdkfnf.request.v20190315.ReportTaskFailedRequest.ReportTaskFailedRequest.set_TaskToken",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_فيليد_ريكويست_ريبورت_تاسك_فيليد_ريكويست_ضبط_خطأ": "aliyunsdkfnf.request.v20190315.ReportTaskFailedRequest.ReportTaskFailedRequest.set_Error",
    "مكتبة_ريكويست_ف_20190315_ريبورت_تاسك_فيليد_ريكويست_ريبورت_تاسك_فيليد_ريكويست_ضبط_كاوس": "aliyunsdkfnf.request.v20190315.ReportTaskFailedRequest.ReportTaskFailedRequest.set_Cause",
    "مكتبة_ريكويست_ف_20190315_قائمة_ستشيدوليس_ريكويست_قائمة_ستشيدوليس_ريكويست": "aliyunsdkfnf.request.v20190315.ListSchedulesRequest.ListSchedulesRequest",
    "مكتبة_ريكويست_ف_20190315_قائمة_ستشيدوليس_ريكويست_قائمة_ستشيدوليس_ريكويست_جلب_التالي_توكين": "aliyunsdkfnf.request.v20190315.ListSchedulesRequest.ListSchedulesRequest.get_NextToken",
    "مكتبة_ريكويست_ف_20190315_قائمة_ستشيدوليس_ريكويست_قائمة_ستشيدوليس_ريكويست_جلب_حد": "aliyunsdkfnf.request.v20190315.ListSchedulesRequest.ListSchedulesRequest.get_Limit",
    "مكتبة_ريكويست_ف_20190315_قائمة_ستشيدوليس_ريكويست_قائمة_ستشيدوليس_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.ListSchedulesRequest.ListSchedulesRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_قائمة_ستشيدوليس_ريكويست_قائمة_ستشيدوليس_ريكويست_ضبط_التالي_توكين": "aliyunsdkfnf.request.v20190315.ListSchedulesRequest.ListSchedulesRequest.set_NextToken",
    "مكتبة_ريكويست_ف_20190315_قائمة_ستشيدوليس_ريكويست_قائمة_ستشيدوليس_ريكويست_ضبط_حد": "aliyunsdkfnf.request.v20190315.ListSchedulesRequest.ListSchedulesRequest.set_Limit",
    "مكتبة_ريكويست_ف_20190315_قائمة_ستشيدوليس_ريكويست_قائمة_ستشيدوليس_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.ListSchedulesRequest.ListSchedulesRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_قائمة_فلوس_ريكويست_قائمة_فلوس_ريكويست": "aliyunsdkfnf.request.v20190315.ListFlowsRequest.ListFlowsRequest",
    "مكتبة_ريكويست_ف_20190315_قائمة_فلوس_ريكويست_قائمة_فلوس_ريكويست_جلب_التالي_توكين": "aliyunsdkfnf.request.v20190315.ListFlowsRequest.ListFlowsRequest.get_NextToken",
    "مكتبة_ريكويست_ف_20190315_قائمة_فلوس_ريكويست_قائمة_فلوس_ريكويست_جلب_حد": "aliyunsdkfnf.request.v20190315.ListFlowsRequest.ListFlowsRequest.get_Limit",
    "مكتبة_ريكويست_ف_20190315_قائمة_فلوس_ريكويست_قائمة_فلوس_ريكويست_ضبط_التالي_توكين": "aliyunsdkfnf.request.v20190315.ListFlowsRequest.ListFlowsRequest.set_NextToken",
    "مكتبة_ريكويست_ف_20190315_قائمة_فلوس_ريكويست_قائمة_فلوس_ريكويست_ضبط_حد": "aliyunsdkfnf.request.v20190315.ListFlowsRequest.ListFlowsRequest.set_Limit",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_جلب_التالي_توكين": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.get_NextToken",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_جلب_حد": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.get_Limit",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_جلب_ستاتوس": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.get_Status",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_جلب_ستارتيد_وقت_بداية": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.get_StartedTimeBegin",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_جلب_ستارتيد_وقت_نهاية": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.get_StartedTimeEnd",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_جلب_فلو_اسم": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.get_FlowName",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_جلب_يكسيكوتيون_اسم_بريفيكس": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.get_ExecutionNamePrefix",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_ضبط_التالي_توكين": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.set_NextToken",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_ضبط_حد": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.set_Limit",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_ضبط_ستاتوس": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.set_Status",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_ضبط_ستارتيد_وقت_بداية": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.set_StartedTimeBegin",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_ضبط_ستارتيد_وقت_نهاية": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.set_StartedTimeEnd",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_ضبط_فلو_اسم": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.set_FlowName",
    "مكتبة_ريكويست_ف_20190315_قائمة_يكسيكوتيونس_ريكويست_قائمة_يكسيكوتيونس_ريكويست_ضبط_يكسيكوتيون_اسم_بريفيكس": "aliyunsdkfnf.request.v20190315.ListExecutionsRequest.ListExecutionsRequest.set_ExecutionNamePrefix",
    "مكتبة_يندبوينت_يندبوينت_بيانات": "aliyunsdkfnf.endpoint.EndpointData",
    "مكتبة_يندبوينت_يندبوينت_بيانات_جلب_يندبوينت_ريجيونال": "aliyunsdkfnf.endpoint.EndpointData.getEndpointRegional",
    "مكتبة_يندبوينت_يندبوينت_بيانات_جلب_يندبوينت_طبّق": "aliyunsdkfnf.endpoint.EndpointData.getEndpointMap",
}

ALIYUNSDKFNF_CONSTS = {
}

IMPORT_MODULES = ['aliyunsdkfnf', 'aliyunsdkfnf.endpoint', 'aliyunsdkfnf.request.v20190315.CreateFlowRequest', 'aliyunsdkfnf.request.v20190315.CreateScheduleRequest', 'aliyunsdkfnf.request.v20190315.DeleteFlowRequest', 'aliyunsdkfnf.request.v20190315.DeleteScheduleRequest', 'aliyunsdkfnf.request.v20190315.DescribeExecutionRequest', 'aliyunsdkfnf.request.v20190315.DescribeFlowRequest', 'aliyunsdkfnf.request.v20190315.DescribeScheduleRequest', 'aliyunsdkfnf.request.v20190315.GetExecutionHistoryRequest', 'aliyunsdkfnf.request.v20190315.ListExecutionsRequest', 'aliyunsdkfnf.request.v20190315.ListFlowsRequest', 'aliyunsdkfnf.request.v20190315.ListSchedulesRequest', 'aliyunsdkfnf.request.v20190315.ReportTaskFailedRequest', 'aliyunsdkfnf.request.v20190315.ReportTaskSucceededRequest', 'aliyunsdkfnf.request.v20190315.StartExecutionRequest', 'aliyunsdkfnf.request.v20190315.StartSyncExecutionRequest', 'aliyunsdkfnf.request.v20190315.StopExecutionRequest', 'aliyunsdkfnf.request.v20190315.UpdateFlowRequest', 'aliyunsdkfnf.request.v20190315.UpdateScheduleRequest']
IMPORT_CHECK = r"(?<![\w.])(?:aliyunsdkfnf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIYUNSDKFNF_HELP = [
    "# aliyunsdkfnf - مكتبة aliyunsdkfnf للغة APL",
]

_ALIYUNSDKFNF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aliyunsdkfnf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIYUNSDKFNF_CONSTS:
        return ALIYUNSDKFNF_CONSTS[word]
    if word in ALIYUNSDKFNF_FUNCS:
        return ALIYUNSDKFNF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIYUNSDKFNF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIYUNSDKFNF_TOKEN.sub(_aliyunsdkfnf_replace, text)
