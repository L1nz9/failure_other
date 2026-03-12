# Check failure codes is Other and fields are completed
if workType in ['CM','PCM']:
    where = " exists(select 1 from failurereport where wonum = :wonum and siteid = :siteid and type = 'PROBLEM' and failurecode = 'OTHER') "
    otherFRExistSet = mbo.getMboSet("$FAILUREREPORT_" + mbo.getString("WONUM") + "_" + mbo.getString("SITEID"), "DUMMY_TABLE", where)
    #if mbo.getMboSet("FAILUREREPORT").isEmpty():
    if not otherFRExistSet.isEmpty():
        if mbo.isNull("RR_OTHER_PROBLEM") or mbo.isNull("RR_OTHER_CAUSE") or mbo.isNull("RR_OTHER_REMEDY"):
            setError("Enter FAILURE CODES to Other and need to fill out fields on the Work Order.","msgInfo") 