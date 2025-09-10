from khl.card import Card, CardMessage, Module, Types, Element

def ticket_panel() -> CardMessage:
    return CardMessage(Card(
        Module.Header('🎫 需要协助？点击下方按钮创建工单'),
        Module.ActionGroup(Element.Button('创建工单', 'create_ticket', Types.Click.RETURN_VAL, theme=Types.Theme.PRIMARY)),
        theme=Types.Theme.INFO))

def ticket_ctrl(channel_id: str) -> CardMessage:
    return CardMessage(Card(
        Module.Header(f'工单 #{channel_id[-4:]} 控制面板'),
        Module.ActionGroup(
            Element.Button('关闭', f'close_{channel_id}', Types.Click.RETURN_VAL, theme=Types.Theme.DANGER),
            Element.Button('认领', f'claim_{channel_id}', Types.Click.RETURN_VAL, theme=Types.Theme.SUCCESS)),
        theme=Types.Theme.INFO))