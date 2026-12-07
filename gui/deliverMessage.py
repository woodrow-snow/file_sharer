def deliver_message(msg, m_stream, cid):
    # preparing json
    messsage = {
        "type": "message",
        'msg': msg,
        'name': cid.get('name'),
        'id': cid.get('id'),
        'received': False,
    }

    m_stream.put(messsage)