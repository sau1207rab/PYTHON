try {
  console.log("SentEmailApprover_c Value:", value);

  if ($variables.StatusCdChanged && $variables.EscalationSafetyReviewChanged && $variables.StatusCd === 'ORA_SVC_RESOLVED' && $variables.EscalationSafetyReview_c === 'YES') {
    const baseUrl = `${window.location.protocol}//${window.location.host}`;
    console.log(baseUrl);

    const emailPayload = {
      fromName: "Novarad Support",
      fromAddress: "saurabh.kushwaha@suavisinc.com",
      toAddress: "saurabh.kushwaha@suavisinc.com",
      ccAddress: null,
      bccAddress: null,
      subject: "Approval Required for Service Request",
      body: `Please review and provide your approval for the Service Request. Fill in the required information using the attached document or follow the provided link.
              <p>
                <a href="https://ibawqy-test.fa.ocs.oraclecloud.com/fscmUI/redwood/service?Id={{$srNumber$}}&puid={{$srId$}}&view=foldout">{{$RecordName$}}" target="_blank" style="background-color: #007bff; color: white; padding: 10px 15px; text-decoration: none; border-radius: 5px;">Review and Approve</a>
              </p>`
    };

    const response = await fetch(`${baseUrl}/crmRestApi/connectorApi/messages/send`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify(emailPayload)
    });

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`Email API call failed: ${response.status} - ${errorText}`);
    }

    await Actions.fireNotificationEvent(context, {
      type: 'success',
      summary: 'Email Sent',
      message: 'Approval email was sent successfully.'
    });
  }

} catch (error) {
  console.error('Error in OnFieldChangeSendEmail:', error);
  await Actions.fireNotificationEvent(context, {
    type: 'error',
    summary: 'Error Occurred',
    message: error.message || 'Unknown error'
  });
}
