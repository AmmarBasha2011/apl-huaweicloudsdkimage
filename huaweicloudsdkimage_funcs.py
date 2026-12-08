"""مولّد تلقائياً — مكتبة huaweicloudsdkimage لـ APL.

مكتبة huaweicloudsdkimage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية huaweicloudsdkimage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HUAWEICLOUDSDKIMAGE_FUNCS = {
    "هواويكلاودسدكيماج_ف_2_ريجيون_يماج_ريجيون_يماج_ريجيون": "huaweicloudsdkimage.v2.region.image_region.ImageRegion",
    "هواويكلاودسدكيماج_ف_2_ريجيون_يماج_ريجيون_يماج_ريجيون_قيمة_من": "huaweicloudsdkimage.v2.region.image_region.ImageRegion.value_of",
    "هواويكلاودسدكيماج_ف_2_موديل_باوندينج_بوكس_باوندينج_بوكس": "huaweicloudsdkimage.v2.model.bounding_box.BoundingBox",
    "هواويكلاودسدكيماج_ف_2_موديل_باوندينج_بوكس_باوندينج_بوكس_إلى_قاموس": "huaweicloudsdkimage.v2.model.bounding_box.BoundingBox.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_باوندينج_بوكس_باوندينج_بوكس_إلى_نص": "huaweicloudsdkimage.v2.model.bounding_box.BoundingBox.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_ريكابتور_ديتيكت_ريسبونس_نتيجة_ديتيل_ريكابتور_ديتيكت_ريسبونس_نتيجة_ديتيل": "huaweicloudsdkimage.v2.model.recapture_detect_response_result_detail.RecaptureDetectResponseResultDetail",
    "هواويكلاودسدكيماج_ف_2_موديل_ريكابتور_ديتيكت_ريسبونس_نتيجة_ديتيل_ريكابتور_ديتيكت_ريسبونس_نتيجة_ديتيل_إلى_قاموس": "huaweicloudsdkimage.v2.model.recapture_detect_response_result_detail.RecaptureDetectResponseResultDetail.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_ريكابتور_ديتيكت_ريسبونس_نتيجة_ديتيل_ريكابتور_ديتيكت_ريسبونس_نتيجة_ديتيل_إلى_نص": "huaweicloudsdkimage.v2.model.recapture_detect_response_result_detail.RecaptureDetectResponseResultDetail.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_ريكابتور_ديتيكت_ريسبونس_نتيجة_ريكابتور_ديتيكت_ريسبونس_نتيجة": "huaweicloudsdkimage.v2.model.recapture_detect_response_result.RecaptureDetectResponseResult",
    "هواويكلاودسدكيماج_ف_2_موديل_ريكابتور_ديتيكت_ريسبونس_نتيجة_ريكابتور_ديتيكت_ريسبونس_نتيجة_إلى_قاموس": "huaweicloudsdkimage.v2.model.recapture_detect_response_result.RecaptureDetectResponseResult.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_ريكابتور_ديتيكت_ريسبونس_نتيجة_ريكابتور_ديتيكت_ريسبونس_نتيجة_إلى_نص": "huaweicloudsdkimage.v2.model.recapture_detect_response_result.RecaptureDetectResponseResult.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_ريكابتور_ديتيكت_ريق_ريكابتور_ديتيكت_ريق": "huaweicloudsdkimage.v2.model.recapture_detect_req.RecaptureDetectReq",
    "هواويكلاودسدكيماج_ف_2_موديل_ريكابتور_ديتيكت_ريق_ريكابتور_ديتيكت_ريق_إلى_قاموس": "huaweicloudsdkimage.v2.model.recapture_detect_req.RecaptureDetectReq.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_ريكابتور_ديتيكت_ريق_ريكابتور_ديتيكت_ريق_إلى_نص": "huaweicloudsdkimage.v2.model.recapture_detect_req.RecaptureDetectReq.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_سيليبريتي_ريكوجنيتيون_ريق_سيليبريتي_ريكوجنيتيون_ريق": "huaweicloudsdkimage.v2.model.celebrity_recognition_req.CelebrityRecognitionReq",
    "هواويكلاودسدكيماج_ف_2_موديل_سيليبريتي_ريكوجنيتيون_ريق_سيليبريتي_ريكوجنيتيون_ريق_إلى_قاموس": "huaweicloudsdkimage.v2.model.celebrity_recognition_req.CelebrityRecognitionReq.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_سيليبريتي_ريكوجنيتيون_ريق_سيليبريتي_ريكوجنيتيون_ريق_إلى_نص": "huaweicloudsdkimage.v2.model.celebrity_recognition_req.CelebrityRecognitionReq.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_سيليبريتي_ريكوجنيتيون_نتيجة_بودي_سيليبريتي_ريكوجنيتيون_نتيجة_بودي": "huaweicloudsdkimage.v2.model.celebrity_recognition_result_body.CelebrityRecognitionResultBody",
    "هواويكلاودسدكيماج_ف_2_موديل_سيليبريتي_ريكوجنيتيون_نتيجة_بودي_سيليبريتي_ريكوجنيتيون_نتيجة_بودي_إلى_قاموس": "huaweicloudsdkimage.v2.model.celebrity_recognition_result_body.CelebrityRecognitionResultBody.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_سيليبريتي_ريكوجنيتيون_نتيجة_بودي_سيليبريتي_ريكوجنيتيون_نتيجة_بودي_إلى_نص": "huaweicloudsdkimage.v2.model.celebrity_recognition_result_body.CelebrityRecognitionResultBody.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_ريكابتور_ديتيكت_ريسبونس_شغّل_ريكابتور_ديتيكت_ريسبونس": "huaweicloudsdkimage.v2.model.run_recapture_detect_response.RunRecaptureDetectResponse",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_ريكابتور_ديتيكت_ريسبونس_شغّل_ريكابتور_ديتيكت_ريسبونس_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_recapture_detect_response.RunRecaptureDetectResponse.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_ريكابتور_ديتيكت_ريسبونس_شغّل_ريكابتور_ديتيكت_ريسبونس_إلى_نص": "huaweicloudsdkimage.v2.model.run_recapture_detect_response.RunRecaptureDetectResponse.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_ريكابتور_ديتيكت_ريكويست_شغّل_ريكابتور_ديتيكت_ريكويست": "huaweicloudsdkimage.v2.model.run_recapture_detect_request.RunRecaptureDetectRequest",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_ريكابتور_ديتيكت_ريكويست_شغّل_ريكابتور_ديتيكت_ريكويست_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_recapture_detect_request.RunRecaptureDetectRequest.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_ريكابتور_ديتيكت_ريكويست_شغّل_ريكابتور_ديتيكت_ريكويست_إلى_نص": "huaweicloudsdkimage.v2.model.run_recapture_detect_request.RunRecaptureDetectRequest.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_سيليبريتي_ريكوجنيتيون_ريسبونس_شغّل_سيليبريتي_ريكوجنيتيون_ريسبونس": "huaweicloudsdkimage.v2.model.run_celebrity_recognition_response.RunCelebrityRecognitionResponse",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_سيليبريتي_ريكوجنيتيون_ريسبونس_شغّل_سيليبريتي_ريكوجنيتيون_ريسبونس_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_celebrity_recognition_response.RunCelebrityRecognitionResponse.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_سيليبريتي_ريكوجنيتيون_ريسبونس_شغّل_سيليبريتي_ريكوجنيتيون_ريسبونس_إلى_نص": "huaweicloudsdkimage.v2.model.run_celebrity_recognition_response.RunCelebrityRecognitionResponse.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_سيليبريتي_ريكوجنيتيون_ريكويست_شغّل_سيليبريتي_ريكوجنيتيون_ريكويست": "huaweicloudsdkimage.v2.model.run_celebrity_recognition_request.RunCelebrityRecognitionRequest",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_سيليبريتي_ريكوجنيتيون_ريكويست_شغّل_سيليبريتي_ريكوجنيتيون_ريكويست_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_celebrity_recognition_request.RunCelebrityRecognitionRequest.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_سيليبريتي_ريكوجنيتيون_ريكويست_شغّل_سيليبريتي_ريكوجنيتيون_ريكويست_إلى_نص": "huaweicloudsdkimage.v2.model.run_celebrity_recognition_request.RunCelebrityRecognitionRequest.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_تاجينج_ريسبونس_شغّل_يماج_تاجينج_ريسبونس": "huaweicloudsdkimage.v2.model.run_image_tagging_response.RunImageTaggingResponse",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_تاجينج_ريسبونس_شغّل_يماج_تاجينج_ريسبونس_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_image_tagging_response.RunImageTaggingResponse.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_تاجينج_ريسبونس_شغّل_يماج_تاجينج_ريسبونس_إلى_نص": "huaweicloudsdkimage.v2.model.run_image_tagging_response.RunImageTaggingResponse.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_تاجينج_ريكويست_شغّل_يماج_تاجينج_ريكويست": "huaweicloudsdkimage.v2.model.run_image_tagging_request.RunImageTaggingRequest",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_تاجينج_ريكويست_شغّل_يماج_تاجينج_ريكويست_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_image_tagging_request.RunImageTaggingRequest.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_تاجينج_ريكويست_شغّل_يماج_تاجينج_ريكويست_إلى_نص": "huaweicloudsdkimage.v2.model.run_image_tagging_request.RunImageTaggingRequest.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ديت_ريسبونس_شغّل_يماج_ميديا_تاجينج_ديت_ريسبونس": "huaweicloudsdkimage.v2.model.run_image_media_tagging_det_response.RunImageMediaTaggingDetResponse",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ديت_ريسبونس_شغّل_يماج_ميديا_تاجينج_ديت_ريسبونس_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_image_media_tagging_det_response.RunImageMediaTaggingDetResponse.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ديت_ريسبونس_شغّل_يماج_ميديا_تاجينج_ديت_ريسبونس_إلى_نص": "huaweicloudsdkimage.v2.model.run_image_media_tagging_det_response.RunImageMediaTaggingDetResponse.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ديت_ريكويست_شغّل_يماج_ميديا_تاجينج_ديت_ريكويست": "huaweicloudsdkimage.v2.model.run_image_media_tagging_det_request.RunImageMediaTaggingDetRequest",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ديت_ريكويست_شغّل_يماج_ميديا_تاجينج_ديت_ريكويست_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_image_media_tagging_det_request.RunImageMediaTaggingDetRequest.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ديت_ريكويست_شغّل_يماج_ميديا_تاجينج_ديت_ريكويست_إلى_نص": "huaweicloudsdkimage.v2.model.run_image_media_tagging_det_request.RunImageMediaTaggingDetRequest.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ريسبونس_شغّل_يماج_ميديا_تاجينج_ريسبونس": "huaweicloudsdkimage.v2.model.run_image_media_tagging_response.RunImageMediaTaggingResponse",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ريسبونس_شغّل_يماج_ميديا_تاجينج_ريسبونس_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_image_media_tagging_response.RunImageMediaTaggingResponse.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ريسبونس_شغّل_يماج_ميديا_تاجينج_ريسبونس_إلى_نص": "huaweicloudsdkimage.v2.model.run_image_media_tagging_response.RunImageMediaTaggingResponse.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ريكويست_شغّل_يماج_ميديا_تاجينج_ريكويست": "huaweicloudsdkimage.v2.model.run_image_media_tagging_request.RunImageMediaTaggingRequest",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ريكويست_شغّل_يماج_ميديا_تاجينج_ريكويست_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_image_media_tagging_request.RunImageMediaTaggingRequest.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_ميديا_تاجينج_ريكويست_شغّل_يماج_ميديا_تاجينج_ريكويست_إلى_نص": "huaweicloudsdkimage.v2.model.run_image_media_tagging_request.RunImageMediaTaggingRequest.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريسبونس_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريسبونس": "huaweicloudsdkimage.v2.model.run_image_main_object_detection_response.RunImageMainObjectDetectionResponse",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريسبونس_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريسبونس_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_image_main_object_detection_response.RunImageMainObjectDetectionResponse.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريسبونس_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريسبونس_إلى_نص": "huaweicloudsdkimage.v2.model.run_image_main_object_detection_response.RunImageMainObjectDetectionResponse.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريكويست_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريكويست": "huaweicloudsdkimage.v2.model.run_image_main_object_detection_request.RunImageMainObjectDetectionRequest",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريكويست_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريكويست_إلى_قاموس": "huaweicloudsdkimage.v2.model.run_image_main_object_detection_request.RunImageMainObjectDetectionRequest.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريكويست_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ريكويست_إلى_نص": "huaweicloudsdkimage.v2.model.run_image_main_object_detection_request.RunImageMainObjectDetectionRequest.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_باوندينج_بوكس_يماج_تاجينج_باوندينج_بوكس": "huaweicloudsdkimage.v2.model.image_tagging_bounding_box.ImageTaggingBoundingBox",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_باوندينج_بوكس_يماج_تاجينج_باوندينج_بوكس_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_tagging_bounding_box.ImageTaggingBoundingBox.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_باوندينج_بوكس_يماج_تاجينج_باوندينج_بوكس_إلى_نص": "huaweicloudsdkimage.v2.model.image_tagging_bounding_box.ImageTaggingBoundingBox.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_ريسبونس_نتيجة_يماج_تاجينج_ريسبونس_نتيجة": "huaweicloudsdkimage.v2.model.image_tagging_response_result.ImageTaggingResponseResult",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_ريسبونس_نتيجة_يماج_تاجينج_ريسبونس_نتيجة_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_tagging_response_result.ImageTaggingResponseResult.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_ريسبونس_نتيجة_يماج_تاجينج_ريسبونس_نتيجة_إلى_نص": "huaweicloudsdkimage.v2.model.image_tagging_response_result.ImageTaggingResponseResult.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_ريق_يماج_تاجينج_ريق": "huaweicloudsdkimage.v2.model.image_tagging_req.ImageTaggingReq",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_ريق_يماج_تاجينج_ريق_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_tagging_req.ImageTaggingReq.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_ريق_يماج_تاجينج_ريق_إلى_نص": "huaweicloudsdkimage.v2.model.image_tagging_req.ImageTaggingReq.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_عنصر_بودي_تعريب_تاج_يماج_تاجينج_عنصر_بودي_I_18_ن_تاج": "huaweicloudsdkimage.v2.model.image_tagging_item_body_i18n_tag.ImageTaggingItemBodyI18nTag",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_عنصر_بودي_تعريب_تاج_يماج_تاجينج_عنصر_بودي_I_18_ن_تاج_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_tagging_item_body_i18n_tag.ImageTaggingItemBodyI18nTag.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_عنصر_بودي_تعريب_تاج_يماج_تاجينج_عنصر_بودي_I_18_ن_تاج_إلى_نص": "huaweicloudsdkimage.v2.model.image_tagging_item_body_i18n_tag.ImageTaggingItemBodyI18nTag.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_عنصر_بودي_تعريب_نوع_يماج_تاجينج_عنصر_بودي_I_18_ن_نوع": "huaweicloudsdkimage.v2.model.image_tagging_item_body_i18n_type.ImageTaggingItemBodyI18nType",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_عنصر_بودي_تعريب_نوع_يماج_تاجينج_عنصر_بودي_I_18_ن_نوع_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_tagging_item_body_i18n_type.ImageTaggingItemBodyI18nType.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_عنصر_بودي_تعريب_نوع_يماج_تاجينج_عنصر_بودي_I_18_ن_نوع_إلى_نص": "huaweicloudsdkimage.v2.model.image_tagging_item_body_i18n_type.ImageTaggingItemBodyI18nType.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_عنصر_بودي_يماج_تاجينج_عنصر_بودي": "huaweicloudsdkimage.v2.model.image_tagging_item_body.ImageTaggingItemBody",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_عنصر_بودي_يماج_تاجينج_عنصر_بودي_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_tagging_item_body.ImageTaggingItemBody.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_عنصر_بودي_يماج_تاجينج_عنصر_بودي_إلى_نص": "huaweicloudsdkimage.v2.model.image_tagging_item_body.ImageTaggingItemBody.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_ينستانك_يماج_تاجينج_ينستانك": "huaweicloudsdkimage.v2.model.image_tagging_instance.ImageTaggingInstance",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_ينستانك_يماج_تاجينج_ينستانك_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_tagging_instance.ImageTaggingInstance.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_تاجينج_ينستانك_يماج_تاجينج_ينستانك_إلى_نص": "huaweicloudsdkimage.v2.model.image_tagging_instance.ImageTaggingInstance.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_ريسبونس_نتيجة_يماج_ميديا_تاجينج_ديت_ريسبونس_نتيجة": "huaweicloudsdkimage.v2.model.image_media_tagging_det_response_result.ImageMediaTaggingDetResponseResult",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_ريسبونس_نتيجة_يماج_ميديا_تاجينج_ديت_ريسبونس_نتيجة_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_det_response_result.ImageMediaTaggingDetResponseResult.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_ريسبونس_نتيجة_يماج_ميديا_تاجينج_ديت_ريسبونس_نتيجة_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_det_response_result.ImageMediaTaggingDetResponseResult.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_ريق_يماج_ميديا_تاجينج_ديت_ريق": "huaweicloudsdkimage.v2.model.image_media_tagging_det_req.ImageMediaTaggingDetReq",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_ريق_يماج_ميديا_تاجينج_ديت_ريق_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_det_req.ImageMediaTaggingDetReq.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_ريق_يماج_ميديا_تاجينج_ديت_ريق_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_det_req.ImageMediaTaggingDetReq.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_عنصر_بودي_تعريب_تاج_يماج_ميديا_تاجينج_ديت_عنصر_بودي_I_18_ن_تاج": "huaweicloudsdkimage.v2.model.image_media_tagging_det_item_body_i18n_tag.ImageMediaTaggingDetItemBodyI18nTag",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_عنصر_بودي_تعريب_تاج_يماج_ميديا_تاجينج_ديت_عنصر_بودي_I_18_ن_تاج_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_det_item_body_i18n_tag.ImageMediaTaggingDetItemBodyI18nTag.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_عنصر_بودي_تعريب_تاج_يماج_ميديا_تاجينج_ديت_عنصر_بودي_I_18_ن_تاج_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_det_item_body_i18n_tag.ImageMediaTaggingDetItemBodyI18nTag.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_عنصر_بودي_يماج_ميديا_تاجينج_ديت_عنصر_بودي": "huaweicloudsdkimage.v2.model.image_media_tagging_det_item_body.ImageMediaTaggingDetItemBody",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_عنصر_بودي_يماج_ميديا_تاجينج_ديت_عنصر_بودي_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_det_item_body.ImageMediaTaggingDetItemBody.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_عنصر_بودي_يماج_ميديا_تاجينج_ديت_عنصر_بودي_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_det_item_body.ImageMediaTaggingDetItemBody.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_ينستانك_يماج_ميديا_تاجينج_ديت_ينستانك": "huaweicloudsdkimage.v2.model.image_media_tagging_det_instance.ImageMediaTaggingDetInstance",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_ينستانك_يماج_ميديا_تاجينج_ديت_ينستانك_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_det_instance.ImageMediaTaggingDetInstance.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ديت_ينستانك_يماج_ميديا_تاجينج_ديت_ينستانك_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_det_instance.ImageMediaTaggingDetInstance.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ريسبونس_نتيجة_يماج_ميديا_تاجينج_ريسبونس_نتيجة": "huaweicloudsdkimage.v2.model.image_media_tagging_response_result.ImageMediaTaggingResponseResult",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ريسبونس_نتيجة_يماج_ميديا_تاجينج_ريسبونس_نتيجة_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_response_result.ImageMediaTaggingResponseResult.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ريسبونس_نتيجة_يماج_ميديا_تاجينج_ريسبونس_نتيجة_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_response_result.ImageMediaTaggingResponseResult.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ريق_يماج_ميديا_تاجينج_ريق": "huaweicloudsdkimage.v2.model.image_media_tagging_req.ImageMediaTaggingReq",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ريق_يماج_ميديا_تاجينج_ريق_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_req.ImageMediaTaggingReq.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ريق_يماج_ميديا_تاجينج_ريق_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_req.ImageMediaTaggingReq.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_عنصر_بودي_تعريب_تاج_يماج_ميديا_تاجينج_عنصر_بودي_I_18_ن_تاج": "huaweicloudsdkimage.v2.model.image_media_tagging_item_body_i18n_tag.ImageMediaTaggingItemBodyI18nTag",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_عنصر_بودي_تعريب_تاج_يماج_ميديا_تاجينج_عنصر_بودي_I_18_ن_تاج_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_item_body_i18n_tag.ImageMediaTaggingItemBodyI18nTag.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_عنصر_بودي_تعريب_تاج_يماج_ميديا_تاجينج_عنصر_بودي_I_18_ن_تاج_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_item_body_i18n_tag.ImageMediaTaggingItemBodyI18nTag.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_عنصر_بودي_تعريب_نوع_يماج_ميديا_تاجينج_عنصر_بودي_I_18_ن_نوع": "huaweicloudsdkimage.v2.model.image_media_tagging_item_body_i18n_type.ImageMediaTaggingItemBodyI18nType",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_عنصر_بودي_تعريب_نوع_يماج_ميديا_تاجينج_عنصر_بودي_I_18_ن_نوع_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_item_body_i18n_type.ImageMediaTaggingItemBodyI18nType.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_عنصر_بودي_تعريب_نوع_يماج_ميديا_تاجينج_عنصر_بودي_I_18_ن_نوع_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_item_body_i18n_type.ImageMediaTaggingItemBodyI18nType.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_عنصر_بودي_يماج_ميديا_تاجينج_عنصر_بودي": "huaweicloudsdkimage.v2.model.image_media_tagging_item_body.ImageMediaTaggingItemBody",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_عنصر_بودي_يماج_ميديا_تاجينج_عنصر_بودي_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_item_body.ImageMediaTaggingItemBody.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_عنصر_بودي_يماج_ميديا_تاجينج_عنصر_بودي_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_item_body.ImageMediaTaggingItemBody.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ينستانك_يماج_ميديا_تاجينج_ينستانك": "huaweicloudsdkimage.v2.model.image_media_tagging_instance.ImageMediaTaggingInstance",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ينستانك_يماج_ميديا_تاجينج_ينستانك_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_media_tagging_instance.ImageMediaTaggingInstance.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_ميديا_تاجينج_ينستانك_يماج_ميديا_تاجينج_ينستانك_إلى_نص": "huaweicloudsdkimage.v2.model.image_media_tagging_instance.ImageMediaTaggingInstance.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_مين_وبجيكت_ديتيكتيون_ريق_يماج_مين_وبجيكت_ديتيكتيون_ريق": "huaweicloudsdkimage.v2.model.image_main_object_detection_req.ImageMainObjectDetectionReq",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_مين_وبجيكت_ديتيكتيون_ريق_يماج_مين_وبجيكت_ديتيكتيون_ريق_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_main_object_detection_req.ImageMainObjectDetectionReq.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_مين_وبجيكت_ديتيكتيون_ريق_يماج_مين_وبجيكت_ديتيكتيون_ريق_إلى_نص": "huaweicloudsdkimage.v2.model.image_main_object_detection_req.ImageMainObjectDetectionReq.to_str",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_مين_وبجيكت_ديتيكتيون_ينستانك_يماج_مين_وبجيكت_ديتيكتيون_ينستانك": "huaweicloudsdkimage.v2.model.image_main_object_detection_instance.ImageMainObjectDetectionInstance",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_مين_وبجيكت_ديتيكتيون_ينستانك_يماج_مين_وبجيكت_ديتيكتيون_ينستانك_إلى_قاموس": "huaweicloudsdkimage.v2.model.image_main_object_detection_instance.ImageMainObjectDetectionInstance.to_dict",
    "هواويكلاودسدكيماج_ف_2_موديل_يماج_مين_وبجيكت_ديتيكتيون_ينستانك_يماج_مين_وبجيكت_ديتيكتيون_ينستانك_إلى_نص": "huaweicloudsdkimage.v2.model.image_main_object_detection_instance.ImageMainObjectDetectionInstance.to_str",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_استدعاء_ابي": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.call_api",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_جديد_بويلدير": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.new_builder",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_ريكابتور_ديتيكت_اسينك": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_recapture_detect_async",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_ريكابتور_ديتيكت_اسينك_ينفوكير": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_recapture_detect_async_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_سيليبريتي_ريكوجنيتيون_اسينك": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_celebrity_recognition_async",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_سيليبريتي_ريكوجنيتيون_اسينك_ينفوكير": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_celebrity_recognition_async_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_يماج_تاجينج_اسينك": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_image_tagging_async",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_يماج_تاجينج_اسينك_ينفوكير": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_image_tagging_async_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_يماج_ميديا_تاجينج_اسينك": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_image_media_tagging_async",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_يماج_ميديا_تاجينج_اسينك_ينفوكير": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_image_media_tagging_async_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_يماج_ميديا_تاجينج_ديت_اسينك": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_image_media_tagging_det_async",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_يماج_ميديا_تاجينج_ديت_اسينك_ينفوكير": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_image_media_tagging_det_async_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_يماج_مين_وبجيكت_ديتيكتيون_اسينك": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_image_main_object_detection_async",
    "هواويكلاودسدكيماج_ف_2_يماج_اسينك_كلينت_يماج_اسينك_كلينت_شغّل_يماج_مين_وبجيكت_ديتيكتيون_اسينك_ينفوكير": "huaweicloudsdkimage.v2.image_async_client.ImageAsyncClient.run_image_main_object_detection_async_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت": "huaweicloudsdkimage.v2.image_client.ImageClient",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_استدعاء_ابي": "huaweicloudsdkimage.v2.image_client.ImageClient.call_api",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_جديد_بويلدير": "huaweicloudsdkimage.v2.image_client.ImageClient.new_builder",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_ريكابتور_ديتيكت": "huaweicloudsdkimage.v2.image_client.ImageClient.run_recapture_detect",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_ريكابتور_ديتيكت_ينفوكير": "huaweicloudsdkimage.v2.image_client.ImageClient.run_recapture_detect_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_سيليبريتي_ريكوجنيتيون": "huaweicloudsdkimage.v2.image_client.ImageClient.run_celebrity_recognition",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_سيليبريتي_ريكوجنيتيون_ينفوكير": "huaweicloudsdkimage.v2.image_client.ImageClient.run_celebrity_recognition_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_يماج_تاجينج": "huaweicloudsdkimage.v2.image_client.ImageClient.run_image_tagging",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_يماج_تاجينج_ينفوكير": "huaweicloudsdkimage.v2.image_client.ImageClient.run_image_tagging_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_يماج_ميديا_تاجينج": "huaweicloudsdkimage.v2.image_client.ImageClient.run_image_media_tagging",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_يماج_ميديا_تاجينج_ديت": "huaweicloudsdkimage.v2.image_client.ImageClient.run_image_media_tagging_det",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_يماج_ميديا_تاجينج_ديت_ينفوكير": "huaweicloudsdkimage.v2.image_client.ImageClient.run_image_media_tagging_det_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_يماج_ميديا_تاجينج_ينفوكير": "huaweicloudsdkimage.v2.image_client.ImageClient.run_image_media_tagging_invoker",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_يماج_مين_وبجيكت_ديتيكتيون": "huaweicloudsdkimage.v2.image_client.ImageClient.run_image_main_object_detection",
    "هواويكلاودسدكيماج_ف_2_يماج_كلينت_يماج_كلينت_شغّل_يماج_مين_وبجيكت_ديتيكتيون_ينفوكير": "huaweicloudsdkimage.v2.image_client.ImageClient.run_image_main_object_detection_invoker",
}

HUAWEICLOUDSDKIMAGE_CONSTS = {
}

IMPORT_MODULES = ['huaweicloudsdkimage', 'huaweicloudsdkimage.v2.image_async_client', 'huaweicloudsdkimage.v2.image_client', 'huaweicloudsdkimage.v2.model.bounding_box', 'huaweicloudsdkimage.v2.model.celebrity_recognition_req', 'huaweicloudsdkimage.v2.model.celebrity_recognition_result_body', 'huaweicloudsdkimage.v2.model.image_main_object_detection_instance', 'huaweicloudsdkimage.v2.model.image_main_object_detection_req', 'huaweicloudsdkimage.v2.model.image_media_tagging_det_instance', 'huaweicloudsdkimage.v2.model.image_media_tagging_det_item_body', 'huaweicloudsdkimage.v2.model.image_media_tagging_det_item_body_i18n_tag', 'huaweicloudsdkimage.v2.model.image_media_tagging_det_req', 'huaweicloudsdkimage.v2.model.image_media_tagging_det_response_result', 'huaweicloudsdkimage.v2.model.image_media_tagging_instance', 'huaweicloudsdkimage.v2.model.image_media_tagging_item_body', 'huaweicloudsdkimage.v2.model.image_media_tagging_item_body_i18n_tag', 'huaweicloudsdkimage.v2.model.image_media_tagging_item_body_i18n_type', 'huaweicloudsdkimage.v2.model.image_media_tagging_req', 'huaweicloudsdkimage.v2.model.image_media_tagging_response_result', 'huaweicloudsdkimage.v2.model.image_tagging_bounding_box', 'huaweicloudsdkimage.v2.model.image_tagging_instance', 'huaweicloudsdkimage.v2.model.image_tagging_item_body', 'huaweicloudsdkimage.v2.model.image_tagging_item_body_i18n_tag', 'huaweicloudsdkimage.v2.model.image_tagging_item_body_i18n_type', 'huaweicloudsdkimage.v2.model.image_tagging_req', 'huaweicloudsdkimage.v2.model.image_tagging_response_result', 'huaweicloudsdkimage.v2.model.recapture_detect_req', 'huaweicloudsdkimage.v2.model.recapture_detect_response_result', 'huaweicloudsdkimage.v2.model.recapture_detect_response_result_detail', 'huaweicloudsdkimage.v2.model.run_celebrity_recognition_request', 'huaweicloudsdkimage.v2.model.run_celebrity_recognition_response', 'huaweicloudsdkimage.v2.model.run_image_main_object_detection_request', 'huaweicloudsdkimage.v2.model.run_image_main_object_detection_response', 'huaweicloudsdkimage.v2.model.run_image_media_tagging_det_request', 'huaweicloudsdkimage.v2.model.run_image_media_tagging_det_response', 'huaweicloudsdkimage.v2.model.run_image_media_tagging_request', 'huaweicloudsdkimage.v2.model.run_image_media_tagging_response', 'huaweicloudsdkimage.v2.model.run_image_tagging_request', 'huaweicloudsdkimage.v2.model.run_image_tagging_response', 'huaweicloudsdkimage.v2.model.run_recapture_detect_request', 'huaweicloudsdkimage.v2.model.run_recapture_detect_response', 'huaweicloudsdkimage.v2.region.image_region']
IMPORT_CHECK = r"(?<![\w.])(?:huaweicloudsdkimage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HUAWEICLOUDSDKIMAGE_HELP = [
    "# huaweicloudsdkimage - مكتبة huaweicloudsdkimage للغة APL",
]

_HUAWEICLOUDSDKIMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _huaweicloudsdkimage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HUAWEICLOUDSDKIMAGE_CONSTS:
        return HUAWEICLOUDSDKIMAGE_CONSTS[word]
    if word in HUAWEICLOUDSDKIMAGE_FUNCS:
        return HUAWEICLOUDSDKIMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HUAWEICLOUDSDKIMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HUAWEICLOUDSDKIMAGE_TOKEN.sub(_huaweicloudsdkimage_replace, text)
