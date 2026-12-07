def deliver_message(msg, m_stream, cid):
    # preparing json
    messsage = {
        "type": "message",
        'msg': msg,
        'name': cid.get('name'),
        'id': cid.get('id'),
    }

    m_stream.put(messsage)