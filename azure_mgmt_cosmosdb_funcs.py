"""مولّد تلقائياً — مكتبة azure_mgmt_cosmosdb لـ APL.

إدارة كوزموس.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية azure.mgmt.cosmosdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AZURE_MGMT_COSMOSDB_FUNCS = {
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ARM_بروكسي_ريساورك": "azure.mgmt.cosmosdb.types.ARMProxyResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ARM_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.ARMResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_إنشاء_حدّث_خيارات": "azure.mgmt.cosmosdb.types.CreateUpdateOptions",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ابي_بروبيرتيس": "azure.mgmt.cosmosdb.types.ApiProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_اكاونت_مفتاح_ميتاداتا": "azure.mgmt.cosmosdb.types.AccountKeyMetadata",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_اناليتيكال_ستوراج_كونفيجوراتيون": "azure.mgmt.cosmosdb.types.AnalyticalStorageConfiguration",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_اوتو_وبجراد_بوليسي_ريساورك": "azure.mgmt.cosmosdb.types.AutoUpgradePolicyResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_اوتوسكال_سيتينجس": "azure.mgmt.cosmosdb.types.AutoscaleSettings",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_اوتوسكال_سيتينجس_ريساورك": "azure.mgmt.cosmosdb.types.AutoscaleSettingsResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_اوثينتيكاتيون_ميثود_لداب_بروبيرتيس": "azure.mgmt.cosmosdb.types.AuthenticationMethodLdapProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_باكوب_بوليسي_ميجراتيون_حالة": "azure.mgmt.cosmosdb.types.BackupPolicyMigrationState",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_باكوب_ستشيدول": "azure.mgmt.cosmosdb.types.BackupSchedule",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بروكسي_ريساورك": "azure.mgmt.cosmosdb.types.ProxyResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بريفات_لينك_سيرفيك_كونيكتيون_حالة_بروبيرتي": "azure.mgmt.cosmosdb.types.PrivateLinkServiceConnectionStateProperty",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بريفات_يندبوينت_بروبيرتي": "azure.mgmt.cosmosdb.types.PrivateEndpointProperty",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بريفات_يندبوينت_كونيكتيون": "azure.mgmt.cosmosdb.types.PrivateEndpointConnection",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بريفات_يندبوينت_كونيكتيون_بروبيرتيس": "azure.mgmt.cosmosdb.types.PrivateEndpointConnectionProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بريفيليج": "azure.mgmt.cosmosdb.types.Privilege",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بريفيليج_ريساورك": "azure.mgmt.cosmosdb.types.PrivilegeResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بيانات_ترانسفير_سيرفيك_ريساورك_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.DataTransferServiceResourceCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بيانات_سينتير_ريساورك": "azure.mgmt.cosmosdb.types.DataCenterResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بيانات_سينتير_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.DataCenterResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بيرميسيون": "azure.mgmt.cosmosdb.types.Permission",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بيريوديك_نمط_باكوب_بوليسي": "azure.mgmt.cosmosdb.types.PeriodicModeBackupPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_بيريوديك_نمط_بروبيرتيس": "azure.mgmt.cosmosdb.types.PeriodicModeProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_تابل_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.TableCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_تابل_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.TableCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_تابل_رول_اسيجنمينت_ريساورك": "azure.mgmt.cosmosdb.types.TableRoleAssignmentResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_تابل_رول_اسيجنمينت_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.TableRoleAssignmentResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_تابل_رول_ديفينيتيون_ريساورك": "azure.mgmt.cosmosdb.types.TableRoleDefinitionResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_تابل_رول_ديفينيتيون_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.TableRoleDefinitionResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_تابل_ريساورك": "azure.mgmt.cosmosdb.types.TableResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_تراكيد_ريساورك": "azure.mgmt.cosmosdb.types.TrackedResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ثراوغبوت_بوكيت_ريساورك": "azure.mgmt.cosmosdb.types.ThroughputBucketResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ثراوغبوت_بوليسي_ريساورك": "azure.mgmt.cosmosdb.types.ThroughputPolicyResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ثراوغبوت_سيتينجس_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.ThroughputSettingsUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ثراوغبوت_سيتينجس_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.ThroughputSettingsUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ثراوغبوت_سيتينجس_ريساورك": "azure.mgmt.cosmosdb.types.ThroughputSettingsResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جراف_API_كومبوت_سيرفيك_ريساورك_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.GraphAPIComputeServiceResourceCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_جراف_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.GremlinGraphCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_جراف_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.GremlinGraphCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_جراف_ريساورك": "azure.mgmt.cosmosdb.types.GremlinGraphResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_داتاباس_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.GremlinDatabaseCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_داتاباس_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.GremlinDatabaseCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_داتاباس_ريساورك": "azure.mgmt.cosmosdb.types.GremlinDatabaseResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_داتاباس_ريستور_ريساورك": "azure.mgmt.cosmosdb.types.GremlinDatabaseRestoreResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_رول_اسيجنمينت_ريساورك": "azure.mgmt.cosmosdb.types.GremlinRoleAssignmentResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_رول_اسيجنمينت_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.GremlinRoleAssignmentResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_رول_ديفينيتيون_ريساورك": "azure.mgmt.cosmosdb.types.GremlinRoleDefinitionResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_جريملين_رول_ديفينيتيون_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.GremlinRoleDefinitionResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_داتاباس_اكاونت_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.DatabaseAccountCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_داتاباس_اكاونت_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.DatabaseAccountCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_داتاباس_اكاونت_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.DatabaseAccountUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_داتاباس_اكاونت_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.DatabaseAccountUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_داتاباس_اكاونت_ريجينيرات_مفتاح_باراميتيرس": "azure.mgmt.cosmosdb.types.DatabaseAccountRegenerateKeyParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_داتاباس_اكاونت_مفاتيح_ميتاداتا": "azure.mgmt.cosmosdb.types.DatabaseAccountKeysMetadata",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_داتاباس_ريستور_ريساورك": "azure.mgmt.cosmosdb.types.DatabaseRestoreResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_رول": "azure.mgmt.cosmosdb.types.Role",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ريجيون_فور_ونلين_وفلين": "azure.mgmt.cosmosdb.types.RegionForOnlineOffline",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ريساورك": "azure.mgmt.cosmosdb.types.Resource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ريساورك_ريستور_باراميتيرس": "azure.mgmt.cosmosdb.types.ResourceRestoreParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ريستور_باراميتيرس": "azure.mgmt.cosmosdb.types.RestoreParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ريستور_باراميتيرس_أساس": "azure.mgmt.cosmosdb.types.RestoreParametersBase",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سباتيال_سبيك": "azure.mgmt.cosmosdb.types.SpatialSpec",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_تريجير_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.SqlTriggerCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_تريجير_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.SqlTriggerCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_تريجير_ريساورك": "azure.mgmt.cosmosdb.types.SqlTriggerResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_داتاباس_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.SqlDatabaseCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_داتاباس_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.SqlDatabaseCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_داتاباس_ريساورك": "azure.mgmt.cosmosdb.types.SqlDatabaseResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_ديديكاتيد_جاتيوي_سيرفيك_ريساورك_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.SqlDedicatedGatewayServiceResourceCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_رول_اسيجنمينت_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.SqlRoleAssignmentCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_رول_اسيجنمينت_ريساورك": "azure.mgmt.cosmosdb.types.SqlRoleAssignmentResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_رول_ديفينيتيون_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.SqlRoleDefinitionCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_رول_ديفينيتيون_ريساورك": "azure.mgmt.cosmosdb.types.SqlRoleDefinitionResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_ستوريد_بروسيدور_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.SqlStoredProcedureCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_ستوريد_بروسيدور_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.SqlStoredProcedureCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_ستوريد_بروسيدور_ريساورك": "azure.mgmt.cosmosdb.types.SqlStoredProcedureResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_كونتينير_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.SqlContainerCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_كونتينير_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.SqlContainerCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_كونتينير_ريساورك": "azure.mgmt.cosmosdb.types.SqlContainerResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_وسير_ديفينيد_فونكتيون_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.SqlUserDefinedFunctionCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_وسير_ديفينيد_فونكتيون_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.SqlUserDefinedFunctionCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سقل_وسير_ديفينيد_فونكتيون_ريساورك": "azure.mgmt.cosmosdb.types.SqlUserDefinedFunctionResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سيد_نود": "azure.mgmt.cosmosdb.types.SeedNode",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سيرتيفيكات": "azure.mgmt.cosmosdb.types.Certificate",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سيرفيك_ريساورك_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.ServiceResourceCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_سيستيم_بيانات": "azure.mgmt.cosmosdb.types.SystemData",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فريد_مفتاح": "azure.mgmt.cosmosdb.types.UniqueKey",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فريد_مفتاح_بوليسي": "azure.mgmt.cosmosdb.types.UniqueKeyPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فليت_ريساورك": "azure.mgmt.cosmosdb.types.FleetResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فليت_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.FleetResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فليت_ريساورك_حدّث": "azure.mgmt.cosmosdb.types.FleetResourceUpdate",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فليتسباك_اكاونت_بروبيرتيس": "azure.mgmt.cosmosdb.types.FleetspaceAccountProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فليتسباك_اكاونت_بروبيرتيس_جلوبال_داتاباس_اكاونت_بروبيرتيس": "azure.mgmt.cosmosdb.types.FleetspaceAccountPropertiesGlobalDatabaseAccountProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فليتسباك_اكاونت_ريساورك": "azure.mgmt.cosmosdb.types.FleetspaceAccountResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فليتسباك_بروبيرتيس": "azure.mgmt.cosmosdb.types.FleetspaceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فليتسباك_بروبيرتيس_ثراوغبوت_بول_كونفيجوراتيون": "azure.mgmt.cosmosdb.types.FleetspacePropertiesThroughputPoolConfiguration",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فليتسباك_حدّث": "azure.mgmt.cosmosdb.types.FleetspaceUpdate",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فليتسباك_ريساورك": "azure.mgmt.cosmosdb.types.FleetspaceResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فول_نص_بوليسي": "azure.mgmt.cosmosdb.types.FullTextPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فول_نص_فهرس_مسار": "azure.mgmt.cosmosdb.types.FullTextIndexPath",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فول_نص_مسار": "azure.mgmt.cosmosdb.types.FullTextPath",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فيرتوال_نيتورك_رول": "azure.mgmt.cosmosdb.types.VirtualNetworkRule",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فيكتور_فهرس": "azure.mgmt.cosmosdb.types.VectorIndex",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فيكتور_يمبيدينج": "azure.mgmt.cosmosdb.types.VectorEmbedding",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فيكتور_يمبيدينج_بوليسي": "azure.mgmt.cosmosdb.types.VectorEmbeddingPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فيلوفير_بوليسي": "azure.mgmt.cosmosdb.types.FailoverPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_فيلوفير_بوليسيس": "azure.mgmt.cosmosdb.types.FailoverPolicies",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كابابيليتي": "azure.mgmt.cosmosdb.types.Capability",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاباسيتي": "azure.mgmt.cosmosdb.types.Capacity",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_تابل_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.CassandraTableCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_تابل_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.CassandraTableCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_تابل_ريساورك": "azure.mgmt.cosmosdb.types.CassandraTableResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_خطأ": "azure.mgmt.cosmosdb.types.CassandraError",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_رول_اسيجنمينت_ريساورك": "azure.mgmt.cosmosdb.types.CassandraRoleAssignmentResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_رول_اسيجنمينت_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.CassandraRoleAssignmentResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_رول_ديفينيتيون_ريساورك": "azure.mgmt.cosmosdb.types.CassandraRoleDefinitionResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_رول_ديفينيتيون_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.CassandraRoleDefinitionResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_ستشيما": "azure.mgmt.cosmosdb.types.CassandraSchema",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_قسّم_مفتاح": "azure.mgmt.cosmosdb.types.CassandraPartitionKey",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_كيسباك_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.CassandraKeyspaceCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_كيسباك_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.CassandraKeyspaceCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كاساندرا_كيسباك_ريساورك": "azure.mgmt.cosmosdb.types.CassandraKeyspaceResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كلوستير_ريساورك": "azure.mgmt.cosmosdb.types.ClusterResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كلوستير_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.ClusterResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كلوستير_مفتاح": "azure.mgmt.cosmosdb.types.ClusterKey",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كلينت_ينكريبتيون_بوليسي": "azure.mgmt.cosmosdb.types.ClientEncryptionPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كلينت_ينكريبتيون_مفتاح_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.ClientEncryptionKeyCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كلينت_ينكريبتيون_مفتاح_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.ClientEncryptionKeyCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كلينت_ينكريبتيون_مفتاح_ريساورك": "azure.mgmt.cosmosdb.types.ClientEncryptionKeyResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كلينت_ينكريبتيون_ينكلوديد_مسار": "azure.mgmt.cosmosdb.types.ClientEncryptionIncludedPath",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كورس_بوليسي": "azure.mgmt.cosmosdb.types.CorsPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كولومن": "azure.mgmt.cosmosdb.types.Column",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كوماند_بوست_بودي": "azure.mgmt.cosmosdb.types.CommandPostBody",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كومبوتيد_بروبيرتي": "azure.mgmt.cosmosdb.types.ComputedProperty",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كومبوسيت_مسار": "azure.mgmt.cosmosdb.types.CompositePath",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كونتينواوس_باكوب_ريستور_لوكاتيون": "azure.mgmt.cosmosdb.types.ContinuousBackupRestoreLocation",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كونتينواوس_نمط_باكوب_بوليسي": "azure.mgmt.cosmosdb.types.ContinuousModeBackupPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كونتينواوس_نمط_بروبيرتيس": "azure.mgmt.cosmosdb.types.ContinuousModeProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كونتينير_قسّم_مفتاح": "azure.mgmt.cosmosdb.types.ContainerPartitionKey",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كونسيستينسي_بوليسي": "azure.mgmt.cosmosdb.types.ConsistencyPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_كونفليكت_ريسولوتيون_بوليسي": "azure.mgmt.cosmosdb.types.ConflictResolutionPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_لوكاتيون": "azure.mgmt.cosmosdb.types.Location",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ماتيرياليزيد_عروض_بويلدير_سيرفيك_ريساورك_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.MaterializedViewsBuilderServiceResourceCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ماناجيد_سيرفيك_يدينتيتي": "azure.mgmt.cosmosdb.types.ManagedServiceIdentity",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ماناجيد_سيرفيك_يدينتيتي_وسير_اسيجنيد_يدينتيتي": "azure.mgmt.cosmosdb.types.ManagedServiceIdentityUserAssignedIdentity",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ماناجيد_كاساندرا_ماناجيد_سيرفيك_يدينتيتي": "azure.mgmt.cosmosdb.types.ManagedCassandraManagedServiceIdentity",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مفتاح_وراب_ميتاداتا": "azure.mgmt.cosmosdb.types.KeyWrapMetadata",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_DB_داتاباس_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.MongoDBDatabaseCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_DB_داتاباس_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.MongoDBDatabaseCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_DB_داتاباس_ريساورك": "azure.mgmt.cosmosdb.types.MongoDBDatabaseResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_DB_كوليكتيون_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.MongoDBCollectionCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_DB_كوليكتيون_إنشاء_حدّث_بروبيرتيس": "azure.mgmt.cosmosdb.types.MongoDBCollectionCreateUpdateProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_DB_كوليكتيون_ريساورك": "azure.mgmt.cosmosdb.types.MongoDBCollectionResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_MI_رول_اسيجنمينت_ريساورك": "azure.mgmt.cosmosdb.types.MongoMIRoleAssignmentResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_MI_رول_اسيجنمينت_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.MongoMIRoleAssignmentResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_MI_رول_ديفينيتيون_ريساورك": "azure.mgmt.cosmosdb.types.MongoMIRoleDefinitionResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_MI_رول_ديفينيتيون_ريساورك_بروبيرتيس": "azure.mgmt.cosmosdb.types.MongoMIRoleDefinitionResourceProperties",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_رول_ديفينيتيون_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.MongoRoleDefinitionCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_رول_ديفينيتيون_ريساورك": "azure.mgmt.cosmosdb.types.MongoRoleDefinitionResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_فهرس": "azure.mgmt.cosmosdb.types.MongoIndex",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_فهرس_خيارات": "azure.mgmt.cosmosdb.types.MongoIndexOptions",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_فهرس_مفاتيح": "azure.mgmt.cosmosdb.types.MongoIndexKeys",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_وسير_ديفينيتيون_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.MongoUserDefinitionCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_مونجو_وسير_ديفينيتيون_ريساورك": "azure.mgmt.cosmosdb.types.MongoUserDefinitionResource",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_نوتيبوك_وركسباك_إنشاء_حدّث_باراميتيرس": "azure.mgmt.cosmosdb.types.NotebookWorkspaceCreateUpdateParameters",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_يب_ادريس_ور_مدى": "azure.mgmt.cosmosdb.types.IpAddressOrRange",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_يكسكلوديد_مسار": "azure.mgmt.cosmosdb.types.ExcludedPath",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ينديكسيس": "azure.mgmt.cosmosdb.types.Indexes",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ينديكسينج_بوليسي": "azure.mgmt.cosmosdb.types.IndexingPolicy",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_ينكلوديد_مسار": "azure.mgmt.cosmosdb.types.IncludedPath",
}

AZURE_MGMT_COSMOSDB_CONSTS = {
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_TYPE_تشيكينج": "azure.mgmt.cosmosdb.TYPE_CHECKING",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_أنواع_TYPE_تشيكينج": "azure.mgmt.cosmosdb.types.TYPE_CHECKING",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_فيرسيون": "azure.mgmt.cosmosdb.VERSION",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_موديلس_TYPE_تشيكينج": "azure.mgmt.cosmosdb.models.TYPE_CHECKING",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_وبيراتيونس_TYPE_تشيكينج": "azure.mgmt.cosmosdb.operations.TYPE_CHECKING",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_يو_TYPE_تشيكينج": "azure.mgmt.cosmosdb.aio.TYPE_CHECKING",
    "أزور_إدارة_كوزموس_مجمت_كوسموسدب_يو_وبيراتيونس_TYPE_تشيكينج": "azure.mgmt.cosmosdb.aio.operations.TYPE_CHECKING",
}

IMPORT_MODULES = ['azure.mgmt.cosmosdb', 'azure.mgmt.cosmosdb.aio', 'azure.mgmt.cosmosdb.aio.operations', 'azure.mgmt.cosmosdb.models', 'azure.mgmt.cosmosdb.operations', 'azure.mgmt.cosmosdb.types']
IMPORT_CHECK = r"(?<![\w.])(?:azure.mgmt.cosmosdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AZURE_MGMT_COSMOSDB_HELP = [
    "# azure_mgmt_cosmosdb - إدارة كوزموس",
]

_AZURE_MGMT_COSMOSDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _azure_mgmt_cosmosdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AZURE_MGMT_COSMOSDB_CONSTS:
        return AZURE_MGMT_COSMOSDB_CONSTS[word]
    if word in AZURE_MGMT_COSMOSDB_FUNCS:
        return AZURE_MGMT_COSMOSDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AZURE_MGMT_COSMOSDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AZURE_MGMT_COSMOSDB_TOKEN.sub(_azure_mgmt_cosmosdb_replace, text)
