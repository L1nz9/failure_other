from psdi.mbo import MboConstants
failureReportSet = mbo.getMboSet("FAILUREREPORT")
failureReportMbo = failureReportSet.moveFirst()
while failureReportMbo:
    if failureReportMbo.getString("TYPE") == "PROBLEM":
        if failureReportMbo.getString("FAILURECODE") == "OTHER":
            mbo.setFieldFlag("RR_OTHER_PROBLEM", MboConstants.REQUIRED, True)
            mbo.setFieldFlag("RR_OTHER_CAUSE", MboConstants.REQUIRED, True)
            mbo.setFieldFlag("RR_OTHER_REMEDY", MboConstants.REQUIRED, True)
    failureReportMbo = failureReportSet.moveNext()